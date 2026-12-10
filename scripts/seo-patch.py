#!/usr/bin/env python3
"""
SEO patch — Dec 2026
Covers:
  2. fellowship.html og:image SVG → PNG (all 7 locales)
  3. Article author schema: Organization → Person (Okan Cimen) across all 7×N articles
  5. Update dateModified to 2026-12-10 on all articles
 10. Add isPartOf schema to all article JSON-LD
"""
import re
from pathlib import Path

BASE   = Path("/Users/okancimen/ClaudeProjects/mgnnetworks.com")
LOCALES = ["en", "es", "fr", "tr", "ar", "ru", "cn"]
TODAY  = "2026-12-10"

NEW_AUTHOR = (
    '{ "@type": "Person", "name": "Okan Cimen", '
    '"jobTitle": "Managing Director", '
    '"url": "https://mgnnetworks.com/en/about.html", '
    '"sameAs": "https://www.linkedin.com/in/okan-cimen/" }'
)

OLD_AUTHOR = '{ "@type": "Organization", "name": "Magenta Networks Pte Ltd", "url": "https://mgnnetworks.com" }'

changes = 0

# ── 2. fellowship.html: SVG → PNG ─────────────────────────────────────────────
for locale in LOCALES:
    fp = BASE / locale / "fellowship.html"
    if not fp.exists():
        continue
    content = fp.read_text("utf-8")
    new = content.replace(
        "https://mgnnetworks.com/og-images/fellowship.svg",
        "https://mgnnetworks.com/og-images/fellowship.png",
    )
    if new != content:
        fp.write_text(new, "utf-8")
        print(f"[2] fellowship.svg→png  {locale}/fellowship.html")
        changes += 1

# ── 3 / 5 / 10. Article HTML patches ──────────────────────────────────────────
for locale in LOCALES:
    insights = BASE / locale / "insights"
    if not insights.exists():
        continue

    insights_url = f"https://mgnnetworks.com/{locale}/insights/"
    IS_PART_OF = (
        f'"isPartOf": {{ "@type": "Blog", "name": "Insights", '
        f'"url": "{insights_url}" }}'
    )

    for fp in sorted(insights.glob("*.html")):
        if fp.name == "index.html":
            continue

        content = fp.read_text("utf-8")
        new = content

        # 3. Author: Organization → Person
        new = new.replace(f'"author": {OLD_AUTHOR},', f'"author": {NEW_AUTHOR},')

        # 5a. dateModified in JSON-LD
        new = re.sub(
            r'"dateModified":\s*"\d{4}-\d{2}-\d{2}"',
            f'"dateModified": "{TODAY}"',
            new,
        )
        # 5b. article:modified_time meta tag
        new = re.sub(
            r'(<meta property="article:modified_time" content=")[^"]*(")',
            rf'\g<1>{TODAY}\g<2>',
            new,
        )

        # 10. isPartOf — insert after "wordCount" if not already present
        if '"isPartOf"' not in new and '"wordCount"' in new:
            new = re.sub(
                r'("wordCount":\s*"\d+")',
                rf'\1,\n    {IS_PART_OF}',
                new,
            )

        if new != content:
            fp.write_text(new, "utf-8")
            print(f"[3/5/10] {locale}/insights/{fp.name}")
            changes += 1

print(f"\nDone — {changes} files updated.")
