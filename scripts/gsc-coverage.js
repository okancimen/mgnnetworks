#!/usr/bin/env node
'use strict';

// Check indexing status of all sitemap URLs via GSC URL Inspection API.
//
// Usage:
//   node gsc-coverage.js              # check all sitemap URLs
//   node gsc-coverage.js --locale=ru  # check only Russian pages
//   node gsc-coverage.js --notindexed # only show non-indexed pages
//   node gsc-coverage.js --limit=20   # check first N URLs (saves quota)
//
// API quota: 2000 req/day per property (shared with other API users).
// Each URL costs 1 request. Use --limit to sample large sites.

const { GoogleAuth } = require('google-auth-library');
const fs = require('fs');
const path = require('path');

const SITE         = 'sc-domain:mgnnetworks.com';
const SITEMAP_INDEX = path.resolve(__dirname, '../sitemap.xml');
const KEY_FILE     = path.resolve(__dirname, 'gsc-service-account.json');
const API          = 'https://searchconsole.googleapis.com/v1/urlInspection/index:inspect';
const DELAY_MS     = 500;

function readLocalSitemap(xmlPath) {
  const xml = fs.readFileSync(xmlPath, 'utf8');
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1].trim());
}

function resolveLocalPath(url) {
  const name = url.replace(/^https?:\/\/[^/]+\//, '');
  return path.resolve(__dirname, '..', name);
}

function loadAllSitemapUrls() {
  const indexUrls = readLocalSitemap(SITEMAP_INDEX);
  const isSitemapIndex = indexUrls.some(u => u.match(/sitemap[^/]*\.xml$/));
  if (isSitemapIndex) {
    return indexUrls.flatMap(u => {
      const local = resolveLocalPath(u);
      return fs.existsSync(local) ? readLocalSitemap(local) : [];
    });
  }
  return indexUrls;
}

// Coverage state → human label
const STATE_LABEL = {
  'VERDICT_UNSPECIFIED': 'Unknown',
  'PASS':                'Indexed ✓',
  'FAIL':                'Not indexed ✗',
  'NEUTRAL':             'Excluded / neutral',
};

const COVERAGE_LABEL = {
  'COVERAGE_UNSPECIFIED':          'Unknown',
  'SUBMITTED_AND_INDEXED':         'Indexed',
  'DUPLICATE_WITHOUT_CANONICAL':   'Duplicate (no canonical)',
  'DUPLICATE_WITH_CANONICAL':      'Duplicate (canonical points elsewhere)',
  'GOOGLE_CHOSE_DIFFERENT_CANONICAL': 'Google chose different canonical',
  'FACETED_NAVIGATION':            'Faceted navigation',
  'NOT_FOLLOWING_ROBOTS_TXT':      'Blocked by robots.txt',
  'PAGE_WITH_REDIRECT':            'Redirect',
  'REDIRECT_ERROR':                'Redirect error',
  'SOFT_404':                      'Soft 404',
  'AUTHORIZED_REDIRECT_ERROR':     'Auth redirect error',
  'NOT_FOUND':                     '404 not found',
  'INDEXED_WITHOUT_CONTENT':       'Indexed without content',
  'CRAWLED_CURRENTLY_NOT_INDEXED': 'Crawled – not indexed',
  'DISCOVERED_CURRENTLY_NOT_INDEXED': 'Discovered – not indexed',
  'ALTERNATE_PAGE':                'Alternate (hreflang)',
  'URL_IS_NOT_ON_GOOGLE':          'Not on Google',
  'BLOCKED_BY_META_TAG':           'Blocked by noindex meta',
  'BLOCKED_BY_HTTP_HEADER':        'Blocked by X-Robots-Tag header',
  'HTTP_ERROR':                    'HTTP error',
};

async function inspect(client, url) {
  try {
    const res = await client.request({
      url: API,
      method: 'POST',
      data: { inspectionUrl: url, siteUrl: SITE },
    });
    const r = res.data.inspectionResult?.indexStatusResult || {};
    return {
      url,
      verdict:       r.verdict || 'VERDICT_UNSPECIFIED',
      coverageState: r.coverageState || 'COVERAGE_UNSPECIFIED',
      robotsTxt:     r.robotsTxtState || '',
      indexing:      r.indexingState || '',
      lastCrawl:     r.lastCrawlTime ? r.lastCrawlTime.slice(0, 10) : '—',
      sitemap:       r.sitemap?.join(', ') || '—',
      referring:     r.referringUrls?.join(', ') || '',
      canonical:     r.googleCanonical || '',
    };
  } catch (err) {
    return {
      url,
      verdict:       'ERROR',
      coverageState: err.response?.data?.error?.message || err.message,
      robotsTxt: '', indexing: '', lastCrawl: '—', sitemap: '—',
      referring: '', canonical: '',
    };
  }
}

async function main() {
  const notIndexedOnly = process.argv.includes('--notindexed');
  const localeArg = process.argv.find(a => a.startsWith('--locale='));
  const locale    = localeArg ? localeArg.split('=')[1] : null;
  const limitArg  = process.argv.find(a => a.startsWith('--limit='));
  const limit     = limitArg ? parseInt(limitArg.split('=')[1]) : Infinity;

  let urls = loadAllSitemapUrls();
  if (locale) urls = urls.filter(u => u.includes(`/${locale}/`));
  if (urls.length > limit) urls = urls.slice(0, limit);

  console.log(`\nChecking ${urls.length} URL(s)${locale ? ` [locale: ${locale}]` : ''}...\n`);

  const credentials = JSON.parse(fs.readFileSync(KEY_FILE, 'utf8'));
  const auth = new GoogleAuth({ credentials, scopes: ['https://www.googleapis.com/auth/webmasters.readonly'] });
  const client = await auth.getClient();

  const results = [];
  for (let i = 0; i < urls.length; i++) {
    process.stdout.write(`  [${String(i+1).padStart(3)}/${urls.length}] ${urls[i].replace('https://mgnnetworks.com', '')} … `);
    const r = await inspect(client, urls[i]);
    results.push(r);
    const label = COVERAGE_LABEL[r.coverageState] || r.coverageState;
    console.log(label);
    if (i < urls.length - 1) await new Promise(res => setTimeout(res, DELAY_MS));
  }

  // ── Summary ───────────────────────────────────────────────────────────────
  const groups = {};
  results.forEach(r => {
    const key = r.coverageState;
    if (!groups[key]) groups[key] = [];
    groups[key].push(r);
  });

  console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('  COVERAGE SUMMARY');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  Object.entries(groups)
    .sort((a, b) => b[1].length - a[1].length)
    .forEach(([state, rows]) => {
      const label = COVERAGE_LABEL[state] || state;
      console.log(`  ${String(rows.length).padStart(4)}  ${label}`);
    });

  // ── Non-indexed detail ────────────────────────────────────────────────────
  const notIndexed = results.filter(r =>
    r.verdict !== 'PASS' && r.verdict !== 'ERROR'
  );

  if (notIndexed.length === 0) {
    console.log('\n  All checked URLs are indexed! ✓');
    return;
  }

  console.log('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
  console.log('  NON-INDEXED PAGES');
  console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');

  const byReason = {};
  notIndexed.forEach(r => {
    const reason = COVERAGE_LABEL[r.coverageState] || r.coverageState;
    if (!byReason[reason]) byReason[reason] = [];
    byReason[reason].push(r);
  });

  Object.entries(byReason)
    .sort((a, b) => b[1].length - a[1].length)
    .forEach(([reason, rows]) => {
      console.log(`\n  [${rows.length}] ${reason}`);
      rows.forEach(r => {
        const short = r.url.replace('https://mgnnetworks.com', '');
        const extra = r.canonical ? `  → canonical: ${r.canonical.replace('https://mgnnetworks.com', '')}` : '';
        console.log(`       • ${short}  (crawled: ${r.lastCrawl})${extra}`);
      });
    });

  console.log('');
}

main().catch(e => { console.error(e.response?.data || e.message); process.exit(1); });
