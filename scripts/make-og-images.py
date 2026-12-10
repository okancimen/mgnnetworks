#!/usr/bin/env python3
"""
Create missing og-image SVGs and convert all 9 to PNG via rsvg-convert.
"""
import subprocess
from pathlib import Path

OG = Path("/Users/okancimen/ClaudeProjects/mgnnetworks.com/og-images")

MAG  = "#E60CD2"
BLUE = "#0FC5ED"
WHITE = "#f5f5f7"
SUB_WHITE = "rgba(245,245,247,0.45)"
MAG_BG = "rgba(230,12,210,0.15)"
BLU_BG = "rgba(15,197,237,0.15)"

def svg(slug, cat_text, cat_color, cat_bg, lines, subtitle, glow_x="40%", glow_y="55%", **_):
    """
    lines: list of (text, color) tuples — max 3 lines.
    Positions are computed based on number of lines.
    """
    n = len(lines)
    if n == 1:
        ys = [315]
    elif n == 2:
        ys = [288, 368]
    else:
        ys = [258, 328, 398]
    sub_y = ys[-1] + 54

    cat_len  = len(cat_text)
    cat_w    = max(100, cat_len * 10 + 36)
    cat_cx   = 107 + cat_w // 2

    line_els = ""
    for i, (txt, col) in enumerate(lines):
        line_els += (
            f'  <text x="107" y="{ys[i]}" '
            f'font-family="-apple-system,\'SF Pro Display\',\'Helvetica Neue\',sans-serif" '
            f'font-size="56" font-weight="800" letter-spacing="-2" fill="{col}">{txt}</text>\n'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
  <defs>
    <radialGradient id="glow" cx="{glow_x}" cy="{glow_y}" r="55%">
      <stop offset="0%" stop-color="{cat_color}" stop-opacity="0.15"/>
      <stop offset="100%" stop-color="#0a0a0a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0a0a"/>
      <stop offset="100%" stop-color="#111111"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="630" fill="url(#bg)"/>
  <rect width="1200" height="630" fill="url(#glow)"/>
  <line x1="0" y1="210" x2="1200" y2="210" stroke="rgba(255,255,255,0.04)" stroke-width="1"/>
  <line x1="0" y1="420" x2="1200" y2="420" stroke="rgba(255,255,255,0.04)" stroke-width="1"/>
  <line x1="400" y1="0" x2="400" y2="630" stroke="rgba(255,255,255,0.04)" stroke-width="1"/>
  <line x1="800" y1="0" x2="800" y2="630" stroke="rgba(255,255,255,0.04)" stroke-width="1"/>
  <rect x="80" y="168" width="5" height="294" rx="3" fill="{cat_color}"/>
  <rect x="107" y="166" width="{cat_w}" height="36" rx="18" fill="{cat_bg}"/>
  <text x="{cat_cx}" y="190" font-family="-apple-system,\'SF Pro Display\',\'Helvetica Neue\',sans-serif" font-size="13" font-weight="700" letter-spacing="2" text-anchor="middle" fill="{cat_color}">{cat_text}</text>
{line_els}  <text x="107" y="{sub_y}" font-family="-apple-system,\'SF Pro Display\',\'Helvetica Neue\',sans-serif" font-size="20" font-weight="400" fill="{SUB_WHITE}" letter-spacing="-0.2">{subtitle}</text>
  <text x="1120" y="580" font-family="-apple-system,\'SF Pro Display\',\'Helvetica Neue\',sans-serif" font-size="15" font-weight="700" text-anchor="end" fill="rgba(245,245,247,0.25)" letter-spacing="0.5">Magenta Networks</text>
  <text x="1120" y="600" font-family="-apple-system,\'SF Pro Display\',\'Helvetica Neue\',sans-serif" font-size="13" font-weight="400" text-anchor="end" fill="rgba(245,245,247,0.15)">mgnnetworks.com</text>
</svg>'''

ARTICLES = [
    dict(
        slug="fellowship-application-guide",
        cat_text="FELLOWSHIP", cat_color=MAG, cat_bg=MAG_BG,
        lines=[
            ("How to Write a", WHITE),
            ("Fellowship Application", WHITE),
            ("That Gets Accepted", MAG),
        ],
        subtitle="Personal statement, CV tailoring, references, and timing.",
    ),
    dict(
        slug="how-to-apply-to-university-abroad",
        cat_text="UNIVERSITY", cat_color=BLUE, cat_bg=BLU_BG,
        lines=[
            ("How to Apply to", WHITE),
            ("University Abroad", BLUE),
        ],
        subtitle="UCAS, Common App, Studielink — complete 2026 guide.",
        glow_x="60%", glow_y="40%",
    ),
    dict(
        slug="how-to-get-a-reference-letter-before-university",
        cat_text="CAREER", cat_color=MAG, cat_bg=MAG_BG,
        lines=[
            ("How to Get a", WHITE),
            ("Reference Letter", WHITE),
            ("Before University", MAG),
        ],
        subtitle="Who can write one, what makes it strong, how to ask.",
    ),
    dict(
        slug="how-to-stand-out-when-job-hunting",
        cat_text="CAREER", cat_color=MAG, cat_bg=MAG_BG,
        lines=[
            ("How to Stand Out", WHITE),
            ("When Job Hunting", MAG),
        ],
        subtitle="10 proven strategies for students and graduates.",
    ),
    dict(
        slug="how-to-write-an-english-cv-for-university",
        cat_text="CAREER", cat_color=MAG, cat_bg=MAG_BG,
        lines=[
            ("How to Write an", WHITE),
            ("English CV", WHITE),
            ("for University", MAG),
        ],
        subtitle="Format, grade conversion, and before/after examples.",
    ),
    dict(
        slug="online-work-experience-for-students",
        cat_text="CAREER", cat_color=MAG, cat_bg=MAG_BG,
        lines=[
            ("Does Online Work", WHITE),
            ("Experience Count?", MAG),
        ],
        subtitle="What students and parents need to know.",
    ),
    dict(
        slug="remote-internship-singapore-asia",
        cat_text="CAREER", cat_color=BLUE, cat_bg=BLU_BG,
        lines=[
            ("Remote Internship", WHITE),
            ("in Singapore & Asia", BLUE),
        ],
        subtitle="Find, apply, and succeed in 2026 — student guide.",
        glow_x="60%", glow_y="40%",
    ),
    dict(
        slug="what-is-a-fellowship-program-and-how-to-apply",
        cat_text="FELLOWSHIP", cat_color=MAG, cat_bg=MAG_BG,
        lines=[
            ("What Is a", WHITE),
            ("Fellowship Program", WHITE),
            ("— and How to Apply", MAG),
        ],
        subtitle="Six types, what selectors look for, 8-step guide.",
    ),
]

# Create SVGs
created = []
for art in ARTICLES:
    svg_path = OG / f"{art['slug']}.svg"
    kwargs = {k: v for k, v in art.items() if k not in ("slug",)}
    content = svg(slug=art["slug"], **kwargs)
    svg_path.write_text(content, "utf-8")
    print(f"SVG created: {svg_path.name}")
    created.append(art["slug"])

# Convert all 9 SVGs to PNG (8 new + what-employers-look-for-in-graduates)
to_convert = created + ["what-employers-look-for-in-graduates"]
errors = 0
for slug in to_convert:
    svg_path = OG / f"{slug}.svg"
    png_path = OG / f"{slug}.png"
    result = subprocess.run(
        ["rsvg-convert", "-w", "1200", "-h", "630", str(svg_path), "-o", str(png_path)],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        size = png_path.stat().st_size // 1024
        print(f"PNG ({size}KB): {slug}.png")
    else:
        print(f"ERROR: {slug} — {result.stderr.strip()}")
        errors += 1

print(f"\n{'All done' if not errors else f'{errors} errors'}. {len(to_convert)} PNGs processed.")
