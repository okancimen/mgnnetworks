#!/usr/bin/env node
'use strict';

// Submit URLs to Google Indexing API
//
// Setup (one-time):
//   1. Google Cloud Console → enable "Web Search Indexing API"
//   2. Create a service account, download JSON key → save as scripts/gsc-service-account.json
//   3. Google Search Console → Settings → Users & permissions →
//      Add the service account email as an OWNER (not just user)
//   4. cd scripts && npm install
//
// Usage:
//   node gsc-index.js              # submit all URLs not yet in submitted.txt
//   node gsc-index.js --locale=ru  # submit only Russian pages
//   node gsc-index.js --dry-run    # list URLs without submitting
//   node gsc-index.js --all        # ignore submitted.txt, submit everything
//
// Quota: default 200 req/day. Increase at console.cloud.google.com if needed.
// submitted.txt tracks successfully submitted URLs — they are skipped on next run.
//
// Order of submission:
//   1. insight articles added or edited since the last run (resent even if in submitted.txt)
//   2. URLs Google rejected earlier because of quota
//   3. every other URL not yet submitted
// Each page is checked first: it must return 200 and match the local file.
// Pages that are not live are not sent and stay queued.
// index-queue.json holds the last processed commit and the two waiting lists.

const { GoogleAuth } = require('google-auth-library');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const SITEMAP_INDEX = path.resolve(__dirname, '../sitemap.xml');
const SUBMITTED_TXT = path.resolve(__dirname, 'submitted.txt');
const QUEUE_JSON    = path.resolve(__dirname, 'index-queue.json');
const ROOT          = path.resolve(__dirname, '..');
const SITE          = 'https://mgnnetworks.com/';
const API           = 'https://indexing.googleapis.com/v3/urlNotifications:publish';
const DELAY_MS      = 1000; // 1 req/s — stay well inside quota

function readLocalSitemap(xmlPath) {
  const xml = fs.readFileSync(xmlPath, 'utf8');
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1].trim());
}

function resolveLocalPath(url) {
  // Convert https://mgnnetworks.com/sitemap-tr.xml → ../sitemap-tr.xml
  const name = url.replace(/^https?:\/\/[^/]+\//, '');
  return path.resolve(__dirname, '..', name);
}

const git = (...args) => execFileSync('git', args, { cwd: ROOT, encoding: 'utf8' }).trim();

function readQueue() {
  return fs.existsSync(QUEUE_JSON)
    ? JSON.parse(fs.readFileSync(QUEUE_JSON, 'utf8'))
    : { commit: git('rev-parse', 'HEAD'), changed: [], quota: [] };
}

// Insight articles added or edited between two commits, newest commit first
function changedArticles(from, to) {
  if (from === to) return [];
  return git('log', '--format=', '--name-only', '--diff-filter=AM', `${from}..${to}`)
    .split('\n')
    .filter(f => /^[a-z]{2}\/insights\/[^/]+\.html$/.test(f) && !f.endsWith('/index.html'))
    .map(f => SITE + f);
}

// Returns null when the page is live and current, otherwise the reason
async function notLive(url) {
  let rel = url.slice(SITE.length);
  if (rel === '' || rel.endsWith('/')) rel += 'index.html';
  const file = path.join(ROOT, rel);
  if (!fs.existsSync(file)) return 'no local file';
  try {
    const res = await fetch(`${url}?v=${Date.now()}`, { redirect: 'manual', signal: AbortSignal.timeout(30000) });
    if (res.status !== 200) return `HTTP ${res.status}`;
    const body = Buffer.from(await res.arrayBuffer());
    return body.equals(fs.readFileSync(file)) ? null : 'live version differs from local file';
  } catch (err) {
    return err.message;
  }
}

async function checkLive(urls) {
  const reasons = new Map();
  const todo = [...urls];
  await Promise.all(Array.from({ length: 6 }, async () => {
    while (todo.length) {
      const url = todo.shift();
      const why = await notLive(url);
      if (why) reasons.set(url, why);
    }
  }));
  return reasons;
}

async function main() {
  const dryRun    = process.argv.includes('--dry-run');
  const submitAll = process.argv.includes('--all');
  const localeArg = process.argv.find(a => a.startsWith('--locale='));
  const locale    = localeArg ? localeArg.split('=')[1] : null;

  const submitted = new Set(
    !submitAll && fs.existsSync(SUBMITTED_TXT)
      ? fs.readFileSync(SUBMITTED_TXT, 'utf8').split('\n').map(l => l.trim()).filter(Boolean)
      : []
  );

  // Expand sitemap index → collect all page URLs from per-locale sitemaps
  const indexUrls = readLocalSitemap(SITEMAP_INDEX);
  const isSitemapIndex = indexUrls.some(u => u.match(/sitemap[^/]*\.xml$/));
  let all;
  if (isSitemapIndex) {
    all = indexUrls.flatMap(u => {
      const local = resolveLocalPath(u);
      return fs.existsSync(local) ? readLocalSitemap(local) : [];
    });
  } else {
    all = indexUrls;
  }

  const filtered = locale ? all.filter(u => u.includes(`/${locale}/`)) : all;

  const queue   = readQueue();
  const head    = git('rev-parse', 'HEAD');
  const known   = new Set(all);
  const changed = [...new Set([...changedArticles(queue.commit, head), ...queue.changed])].filter(u => known.has(u));
  const quota   = queue.quota.filter(u => known.has(u) && !changed.includes(u));
  const inScope = new Set(filtered);
  const ordered = [...new Set([...changed, ...quota, ...filtered.filter(u => !submitted.has(u))])]
    .filter(u => inScope.has(u));

  const reasons = await checkLive(ordered);
  reasons.forEach((why, u) => console.log(`–  not live, not sent: ${u}  (${why})`));
  const urls = ordered.filter(u => !reasons.has(u));

  const skipped = filtered.length - ordered.length;
  const label = u => changed.includes(u) ? 'changed' : quota.includes(u) ? 'quota retry' : 'new';
  console.log(`${urls.length} URL(s) to submit${locale ? ` [locale: ${locale}]` : ''}${skipped ? ` (${skipped} skipped — already in submitted.txt)` : ''}`);

  if (dryRun) {
    urls.forEach(u => console.log(`  [${label(u)}] ${u}`));
    return;
  }

  const keyFile = process.env.GSC_KEY_FILE
    || path.resolve(__dirname, 'gsc-service-account.json');

  if (!fs.existsSync(keyFile)) {
    console.error(`Service account key not found: ${keyFile}`);
    console.error('Set GSC_KEY_FILE env var or place the JSON key at scripts/gsc-service-account.json');
    process.exit(1);
  }

  const credentials = JSON.parse(fs.readFileSync(keyFile, 'utf8'));
  const auth = new GoogleAuth({
    credentials,
    scopes: ['https://www.googleapis.com/auth/indexing'],
  });
  const client = await auth.getClient();

  let ok = 0, fail = 0;
  const waitChanged = new Set(changed);
  const waitQuota   = new Set(quota);
  const saveQueue = () => fs.writeFileSync(QUEUE_JSON,
    JSON.stringify({ commit: head, changed: [...waitChanged], quota: [...waitQuota] }, null, 2) + '\n');
  saveQueue();

  for (const url of urls) {
    try {
      await client.request({
        url: API,
        method: 'POST',
        data: { url, type: 'URL_UPDATED' },
      });
      console.log(`✓  ${url}`);
      if (!submitted.has(url)) fs.appendFileSync(SUBMITTED_TXT, url + '\n');
      submitted.add(url);
      waitChanged.delete(url);
      waitQuota.delete(url);
      saveQueue();
      ok++;
    } catch (err) {
      const msg = err.response?.data?.error?.message || err.message;
      console.error(`✗  ${url}  —  ${msg}`);
      fail++;
      if (err.response?.status === 429) {
        // Quota used up: everything left waits, ahead of other pages next time
        const left = urls.slice(urls.indexOf(url));
        left.forEach(u => { waitChanged.delete(u); waitQuota.add(u); });
        saveQueue();
        console.error(`Quota reached — ${left.length} URL(s) queued for the next run`);
        break;
      }
    }
    if (ok + fail < urls.length) {
      await new Promise(r => setTimeout(r, DELAY_MS));
    }
  }

  console.log(`\nDone — ${ok} submitted, ${fail} failed`);
  if (fail) process.exit(1);
}

main().catch(e => { console.error(e.message); process.exit(1); });
