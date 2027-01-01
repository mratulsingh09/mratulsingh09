"""Generate dark & light SVG assets for mratulsingh09 from scripts/data.json."""
from pathlib import Path
import html
import json

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
DATA = json.loads((ROOT / "scripts" / "data.json").read_text(encoding="utf-8"))

THEMES = {
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "border": "#d0d7de",
        "text": "#1f2328",
        "muted": "#57606a",
        "accent": "#0969da",
        "accent2": "#1a7f37",
        "accent3": "#8250df",
        "chip_bg": "#eaeef2",
        "grid": "#e5e9ee",
        "bar_bg": "#eaeef2",
        "bar_colors": ["#0969da", "#1a7f37", "#8250df", "#bf8700", "#cf222e", "#0a3069", "#57606a", "#1f883d"],
    },
    "dark": {
        "bg": "#0d1117",
        "card": "#161b22",
        "border": "#30363d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "accent": "#58a6ff",
        "accent2": "#3fb950",
        "accent3": "#bc8cff",
        "chip_bg": "#21262d",
        "grid": "#21262d",
        "bar_bg": "#21262d",
        "bar_colors": ["#58a6ff", "#3fb950", "#bc8cff", "#d29922", "#ff7b72", "#79c0ff", "#8b949e", "#56d364"],
    },
}

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

MERGED_PRS = [(x["repo"], x["count"]) for x in DATA["merged_prs"]]
TOTAL_PRS = sum(c for _, c in MERGED_PRS)


def write_svg(name: str, body: str):
    (ASSETS / name).write_text(body, encoding="utf-8")


def make_banner(mode: str, t: dict) -> str:
    import math

    if mode == "dark":
        bg = "#070a10"
        name_color = "#f8fafc"
        tag_color = "#cbd5e1"
        c1 = "#34d399"   # emerald
        c2 = "#38bdf8"   # cyan
        c3 = "#818cf8"   # indigo
        term_bg = "#0d1320"
        term_border = "#1f2a40"
        term_text = "#94a3b8"
        border = "#1e293b"
    else:
        bg = "#faf9f5"
        name_color = "#0f172a"
        tag_color = "#334155"
        c1 = "#059669"
        c2 = "#0284c7"
        c3 = "#4f46e5"
        term_bg = "#ffffff"
        term_border = "#cbd5e1"
        term_text = "#475569"
        border = "#cbd5e1"

    shapes = []

    # Concentric orbital radar rings centered at (690, 148)
    cx, cy = 690, 148
    for rad, op, dash in [(54, 0.30, ""), (96, 0.22, "4,4"), (142, 0.16, ""), (192, 0.10, "6,6")]:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        shapes.append(
            f'  <circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="{c2}" stroke-opacity="{op}" stroke-width="1.1"{da}/>'
        )

    # 3D-style tilted rotating gyroscope ellipses around core (pure SVG SMIL)
    for ang, rx, ry, speed, col, sw in [
        (-22, 118, 42, "9s", c1, 1.8),
        (34, 134, 48, "12s", c2, 1.5),
        (82, 102, 34, "7s", c3, 1.6),
    ]:
        shapes.append(
            f'  <g transform="rotate({ang} {cx} {cy})">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-opacity="0.55" stroke-width="{sw}"/>'
            f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{speed}" repeatCount="indefinite"/>'
            f'<circle cx="{cx+rx}" cy="{cy}" r="4.2" fill="{col}"/></g>'
            f'</g>'
        )

    # Flowing orbital nodes around rings
    for i, (rad, speed, col, sz) in enumerate([
        (54, "7s", c1, 4.0),
        (96, "11s", c2, 4.5),
        (142, "15s", c3, 3.8),
        (192, "20s", c1, 3.2),
    ]):
        shapes.append(
            f'  <g><animateTransform attributeName="transform" type="rotate" from="{i*75} {cx} {cy}" to="{i*75+360} {cx} {cy}" dur="{speed}" repeatCount="indefinite"/>'
            f'<circle cx="{cx+rad}" cy="{cy}" r="{sz}" fill="{col}"/></g>'
        )

    # Subtle diagonal perspective grid lines in background
    for i in range(9):
        x1 = 440 + i * 54
        shapes.append(f'  <line x1="{x1}" y1="0" x2="{x1-60}" y2="336" stroke="{c3}" stroke-opacity="0.09" stroke-width="1"/>')
    for j in range(6):
        y1 = 36 + j * 54
        shapes.append(f'  <line x1="430" y1="{y1}" x2="860" y2="{y1}" stroke="{c2}" stroke-opacity="0.07" stroke-width="1"/>')

    # Glowing central core node
    shapes.append(
        f'  <circle cx="{cx}" cy="{cy}" r="14" fill="{c1}" opacity="0.22">'
        f'<animate attributeName="r" values="12;20;12" dur="3.0s" repeatCount="indefinite"/></circle>'
        f'  <circle cx="{cx}" cy="{cy}" r="6" fill="{c1}"/>'
    )

    # Constellation spokes from core
    for ang_deg, dist, col in [(25, 118, c1), (140, 108, c3), (210, 132, c2), (305, 124, c2), (350, 150, c1)]:
        a = math.radians(ang_deg)
        px = cx + math.cos(a) * dist
        py = cy + math.sin(a) * dist
        shapes.append(
            f'  <line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="{col}" stroke-opacity="0.28" stroke-width="1.1"/>'
            f'  <circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="{col}" opacity="0.9"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 336" width="860" height="336">
  <defs>
    <clipPath id="banner-clip-{mode}">
      <rect width="860" height="336" rx="14"/>
    </clipPath>
    <linearGradient id="name-grad-{mode}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c1}"/>
      <stop offset="52%" stop-color="{c2}"/>
      <stop offset="100%" stop-color="{c3}"/>
    </linearGradient>
    <linearGradient id="left-fade-{mode}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{bg}" stop-opacity="1"/>
      <stop offset="48%" stop-color="{bg}" stop-opacity="0.97"/>
      <stop offset="68%" stop-color="{bg}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="glow1-{mode}" cx="80%" cy="44%" r="40%">
      <stop offset="0%" stop-color="{c1}" stop-opacity="0.20"/>
      <stop offset="55%" stop-color="{c3}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2-{mode}" cx="15%" cy="18%" r="36%">
      <stop offset="0%" stop-color="{c2}" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g clip-path="url(#banner-clip-{mode})">
    <rect width="860" height="336" fill="{bg}"/>
    <rect width="860" height="336" fill="url(#glow1-{mode})"/>
    <rect width="860" height="336" fill="url(#glow2-{mode})"/>
{chr(10).join(shapes)}
    <rect width="585" height="336" fill="url(#left-fade-{mode})"/>
    <rect x="48" y="34" width="176" height="24" rx="12" fill="{term_bg}" stroke="{term_border}" stroke-width="1"/>
    <circle cx="62" cy="46" r="3.5" fill="{c1}">
      <animate attributeName="opacity" values="1;0.3;1" dur="2.0s" repeatCount="indefinite"/>
    </circle>
    <text x="73" y="50" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{c1}" letter-spacing="1.0">B.TECH CSE · INDIA</text>
    <text x="46" y="142" font-family="'Arial Narrow', 'Impact', 'Segoe UI', Helvetica, sans-serif" font-size="86" font-weight="900" fill="{name_color}" letter-spacing="-1.5">ATUL RAJ</text>
    <text x="46" y="220" font-family="'Arial Narrow', 'Impact', 'Segoe UI', Helvetica, sans-serif" font-size="86" font-weight="900" fill="url(#name-grad-{mode})" letter-spacing="-1.5">SINGH</text>
    <text x="50" y="266" font-family="{MONO}" font-size="14.5" font-weight="700" fill="{c1}">while (alive) {{ read(); build(); ship(); }}</text>
    <text x="50" y="291" font-family="{FONT}" font-size="16" font-weight="500" fill="{tag_color}">Engineering real-time AI, APIs, and useful software.</text>
    <g transform="translate(566, 224)">
      <rect width="262" height="84" rx="10" fill="{term_bg}" stroke="{term_border}" stroke-width="1.1" fill-opacity="0.92"/>
      <circle cx="14" cy="14" r="3" fill="#ff5f56"/>
      <circle cx="25" cy="14" r="3" fill="#ffbd2e"/>
      <circle cx="36" cy="14" r="3" fill="#27c93f"/>
      <text x="14" y="38" font-family="{MONO}" font-size="11" fill="{c1}">$ whoami</text>
      <text x="76" y="38" font-family="{MONO}" font-size="11" fill="{name_color}">atul · @mratulsingh09</text>
      <text x="14" y="56" font-family="{MONO}" font-size="11" fill="{c2}">stack</text>
      <text x="76" y="56" font-family="{MONO}" font-size="11" fill="{term_text}">rag · onnx · fastapi · react</text>
      <text x="14" y="74" font-family="{MONO}" font-size="11" fill="{c3}">status</text>
      <text x="76" y="74" font-family="{MONO}" font-size="11" fill="{c1}">shipping &amp; learning daily</text>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="858.5" height="334.5" rx="14" fill="none" stroke="{border}" stroke-width="1.2"/>
</svg>'''


def make_pill(label: str, mode: str, t: dict, width: int = 136, icon: str = "globe", accent: str = "#34d399") -> str:
    bg = "#0f1520" if mode == "dark" else "#ffffff"
    border = "#243044" if mode == "dark" else "#cbd5e1"
    txt = "#f1f5f9" if mode == "dark" else "#0f172a"
    badge_op = "0.18" if mode == "dark" else "0.13"

    if icon == "globe":
        glyph = (
            f'<circle cx="20" cy="20" r="7" fill="none" stroke="{accent}" stroke-width="1.6"/>'
            f'<ellipse cx="20" cy="20" rx="3.2" ry="7" fill="none" stroke="{accent}" stroke-width="1.2"/>'
            f'<line x1="13" y1="20" x2="27" y2="20" stroke="{accent}" stroke-width="1.2"/>'
        )
    elif icon == "pr":
        glyph = (
            f'<circle cx="16.5" cy="15.5" r="2.2" fill="none" stroke="{accent}" stroke-width="1.5"/>'
            f'<circle cx="16.5" cy="24.5" r="2.2" fill="none" stroke="{accent}" stroke-width="1.5"/>'
            f'<circle cx="23.5" cy="24.5" r="2.2" fill="none" stroke="{accent}" stroke-width="1.5"/>'
            f'<line x1="16.5" y1="17.7" x2="16.5" y2="22.3" stroke="{accent}" stroke-width="1.5"/>'
            f'<path d="M18.7 15.5 H21.5 A2 2 0 0 1 23.5 17.5 V22.3" fill="none" stroke="{accent}" stroke-width="1.5"/>'
        )
    elif icon == "linkedin":
        glyph = f'<text x="20" y="24.5" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="800" fill="{accent}">in</text>'
    elif icon == "resume":
        glyph = (
            f'<rect x="14" y="13" width="12" height="14" rx="2" fill="none" stroke="{accent}" stroke-width="1.5"/>'
            f'<line x1="17" y1="17.5" x2="23" y2="17.5" stroke="{accent}" stroke-width="1.3" stroke-linecap="round"/>'
            f'<line x1="17" y1="20.5" x2="23" y2="20.5" stroke="{accent}" stroke-width="1.3" stroke-linecap="round"/>'
            f'<line x1="17" y1="23.5" x2="20.5" y2="23.5" stroke="{accent}" stroke-width="1.3" stroke-linecap="round"/>'
        )
    elif icon == "hf":
        glyph = (
            f'<circle cx="20" cy="20" r="7" fill="none" stroke="{accent}" stroke-width="1.5"/>'
            f'<circle cx="17.5" cy="18.2" r="1" fill="{accent}"/>'
            f'<circle cx="22.5" cy="18.2" r="1" fill="{accent}"/>'
            f'<path d="M16.8 21.5 Q20 24.5 23.2 21.5" fill="none" stroke="{accent}" stroke-width="1.4" stroke-linecap="round"/>'
        )
    else:  # email
        glyph = (
            f'<rect x="13" y="15" width="14" height="10" rx="2" fill="none" stroke="{accent}" stroke-width="1.5"/>'
            f'<path d="M13.5 16 L20 21 L26.5 16" fill="none" stroke="{accent}" stroke-width="1.4" stroke-linejoin="round"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 40" width="{width}" height="40">
  <rect x="0.75" y="0.75" width="{width-1.5}" height="38.5" rx="20" fill="{bg}" stroke="{border}" stroke-width="1.2"/>
  <rect x="0.75" y="0.75" width="{width-1.5}" height="38.5" rx="20" fill="none" stroke="{accent}" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="20" cy="20" r="13" fill="{accent}" fill-opacity="{badge_op}"/>
  {glyph}
  <text x="41" y="24.5" font-family="{FONT}" font-size="13" font-weight="600" fill="{txt}">{html.escape(label)}</text>
</svg>'''


def make_tally(mode: str, t: dict) -> str:
    dark = mode == "dark"
    bg = "#071017" if dark else "#f7f4ec"
    border = "#1b2833" if dark else "#d9d4c7"
    title_col = "#f3efe2" if dark else "#0f172a"
    sub_col = "#94a3b8" if dark else "#475569"
    top_bar = "#34d399" if dark else "#059669"
    bar_col = "#f3efe2" if dark else "#1e293b"
    dot_col = "#38bdf8" if dark else "#0284c7"

    max_cnt = max(cnt for _, cnt in MERGED_PRS) if MERGED_PRS else 1
    row_h = 30
    top_y = 104
    height = top_y + len(MERGED_PRS) * row_h + 24

    # Halftone dot corner decoration
    dots = []
    for r in range(7):
        for c in range(9):
            dx = 740 + c * 13
            dy = 12 + r * 12
            dist = ((dx - 848) ** 2 + (dy - 14) ** 2) ** 0.5
            if dist < 108:
                rad = max(1.0, 3.6 - dist / 36)
                op = max(0.08, 0.45 - dist / 240)
                dots.append(f'  <circle cx="{dx}" cy="{dy}" r="{rad:.1f}" fill="{dot_col}" opacity="{op:.2f}"/>')

    bars = []
    for i, (repo, cnt) in enumerate(MERGED_PRS):
        y = top_y + i * row_h
        label = repo if len(repo) <= 28 else repo[:27] + "…"
        bw = max(18, (cnt / max_cnt) * 520)
        fill = top_bar if i == 0 else bar_col
        bars.append(
            f'  <text x="32" y="{y + 14}" font-family="{MONO}" font-size="11.5" fill="{title_col}">{html.escape(label)}</text>'
            f'  <rect x="268" y="{y}" width="{bw:.1f}" height="18" rx="3" fill="{fill}"/>'
            f'  <text x="{268 + bw + 10:.1f}" y="{y + 14}" font-family="{MONO}" font-size="12" font-weight="700" fill="{title_col}">{cnt}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 {height}" width="860" height="{height}">
  <defs>
    <clipPath id="tally-clip-{mode}">
      <rect width="860" height="{height}" rx="12"/>
    </clipPath>
  </defs>
  <g clip-path="url(#tally-clip-{mode})">
    <rect width="860" height="{height}" fill="{bg}"/>
{chr(10).join(dots)}
    <text x="32" y="54" font-family="'Arial Narrow', 'Impact', 'Segoe UI', Helvetica, sans-serif" font-size="38" font-weight="900" fill="{title_col}" letter-spacing="-0.5">{TOTAL_PRS} MERGED. {len(MERGED_PRS)} PROJECTS.</text>
    <text x="32" y="78" font-family="{FONT}" font-size="13.5" fill="{sub_col}">Pull requests merged into other people&#39;s repositories, {len(MERGED_PRS)} projects so far.</text>
{chr(10).join(bars)}
  </g>
  <rect x="0.75" y="0.75" width="858.5" height="{height-1.5}" rx="12" fill="none" stroke="{border}" stroke-width="1.2"/>
</svg>'''


def make_pipeline(mode: str, t: dict) -> str:
    steps = [
        ("01  IDEA", "Spot a real friction", "attendance · PDFs · APIs", t["accent"]),
        ("02  BUILD", "FastAPI / Node / React", "clean API + live UI", t["accent2"]),
        ("03  INTELLIGENCE", "RAG · ONNX · ML", "ChromaDB · Gemini · ViT", t["accent3"]),
        ("04  SHIP", "GitHub + Vercel", "CI actions & live demos", t["accent"]),
    ]
    nodes = []
    for i, (head, line1, line2, color) in enumerate(steps):
        x = 24 + i * 208
        nodes.append(
            f'  <rect x="{x}" y="46" width="184" height="80" rx="10" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.2"/>'
            f'  <rect x="{x}" y="46" width="184" height="4" rx="2" fill="{color}"/>'
            f'  <text x="{x+14}" y="72" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{color}">{html.escape(head)}</text>'
            f'  <text x="{x+14}" y="94" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["text"]}">{html.escape(line1)}</text>'
            f'  <text x="{x+14}" y="113" font-family="{MONO}" font-size="10.5" fill="{t["muted"]}">{html.escape(line2)}</text>'
        )
        if i < len(steps) - 1:
            ax = x + 186
            nodes.append(
                f'  <path d="M{ax} 86 H{ax+18}" stroke="{t["muted"]}" stroke-width="1.5" stroke-dasharray="3,2"/>'
                f'  <polygon points="{ax+16},82 {ax+22},86 {ax+16},90" fill="{t["muted"]}"/>'
            )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 148" width="860" height="148">
  <rect width="860" height="148" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <text x="24" y="30" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["muted"]}" letter-spacing="0.8">HOW I BUILD  ·  FROM LAB IDEA TO LIVE APP</text>
{chr(10).join(nodes)}
</svg>'''


def make_hero_card(title: str, tag: str, desc1: str, desc2: str, stack: list[str], t: dict) -> str:
    accent = "#34d399" if t["bg"] == "#0d1117" else "#059669"
    accent2 = "#38bdf8" if t["bg"] == "#0d1117" else "#0284c7"
    ui_bg = "#0d1320" if t["bg"] == "#0d1117" else "#ffffff"
    ui_row = "#131c2e" if t["bg"] == "#0d1117" else "#f1f5f9"
    chips = []
    cx = 32
    for s in stack:
        cw = len(s) * 7.2 + 18
        chips.append(
            f'  <rect x="{cx:.1f}" y="136" width="{cw:.1f}" height="24" rx="12" fill="{t["chip_bg"]}" stroke="{accent}" stroke-opacity="0.35" stroke-width="0.9"/>'
            f'<text x="{cx + cw/2:.1f}" y="152" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t["text"]}">{html.escape(s)}</text>'
        )
        cx += cw + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 184" width="860" height="184">
  <defs>
    <clipPath id="nyaya-clip">
      <rect width="860" height="184" rx="12"/>
    </clipPath>
    <linearGradient id="nyaya-bar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent2}"/>
    </linearGradient>
    <linearGradient id="nyaya-bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="{ "0.14" if t["bg"] == "#0d1117" else "0.09" }"/>
    </linearGradient>
    <radialGradient id="nyaya-glow" cx="84%" cy="48%" r="42%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{ "0.24" if t["bg"] == "#0d1117" else "0.15" }"/>
      <stop offset="60%" stop-color="{accent2}" stop-opacity="{ "0.10" if t["bg"] == "#0d1117" else "0.06" }"/>
      <stop offset="100%" stop-color="{t["card"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="nyaya-dots" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{accent}" opacity="{ "0.18" if t["bg"] == "#0d1117" else "0.14" }"/>
    </pattern>
  </defs>
  <g clip-path="url(#nyaya-clip)">
  <rect width="860" height="184" fill="{t["card"]}"/>
  <rect width="860" height="184" fill="url(#nyaya-bg)"/>
  <rect width="860" height="184" fill="url(#nyaya-dots)"/>
  <rect width="860" height="184" fill="url(#nyaya-glow)"/>
  <rect x="0" y="0" width="6" height="184" fill="url(#nyaya-bar)"/>
  <rect x="32" y="24" width="112" height="20" rx="10" fill="{accent}" fill-opacity="0.16"/>
  <text x="88" y="38" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{accent}">{html.escape(tag.upper())}</text>
  <text x="32" y="72" font-family="{FONT}" font-size="25" font-weight="800" fill="{t["text"]}">{html.escape(title)}</text>
  <text x="32" y="99" font-family="{FONT}" font-size="13.5" fill="{t["muted"]}">{html.escape(desc1)}</text>
  <text x="32" y="119" font-family="{FONT}" font-size="13.5" fill="{t["muted"]}">{html.escape(desc2)}</text>
{chr(10).join(chips)}
  <g transform="translate(558, 22)">
    <rect width="276" height="140" rx="10" fill="{ui_bg}" stroke="{t["border"]}" stroke-width="1.1"/>
    <rect x="12" y="12" width="252" height="24" rx="6" fill="{ui_row}" stroke="{t["border"]}" stroke-width="0.8"/>
    <circle cx="24" cy="24" r="4" fill="none" stroke="{accent}" stroke-width="1.3"/>
    <text x="36" y="28" font-family="{MONO}" font-size="10" fill="{t["text"]}">Article 21 privacy precedent...</text>
    <rect x="12" y="46" width="252" height="38" rx="6" fill="{ui_row}"/>
    <text x="20" y="61" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{accent2}">Puttaswamy v. Union of India</text>
    <text x="20" y="75" font-family="{FONT}" font-size="9" fill="{t["muted"]}">(2017) 10 SCC 1 · Right to privacy...</text>
    <rect x="220" y="52" width="36" height="16" rx="8" fill="{accent}" fill-opacity="0.18"/>
    <text x="238" y="63" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="{accent}">96%</text>
    <rect x="12" y="92" width="252" height="38" rx="6" fill="{ui_row}"/>
    <text x="20" y="107" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{accent2}">Maneka Gandhi v. Union</text>
    <text x="20" y="121" font-family="{FONT}" font-size="9" fill="{t["muted"]}">(1978) 1 SCC 248 · Due process...</text>
    <rect x="220" y="98" width="36" height="16" rx="8" fill="{accent2}" fill-opacity="0.18"/>
    <text x="238" y="109" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="{accent2}">91%</text>
  </g>
  </g>
  <rect x="0.75" y="0.75" width="858.5" height="182.5" rx="12" fill="none" stroke="{accent}" stroke-opacity="0.38" stroke-width="1.2"/>
</svg>'''


def make_card(title: str, tag: str, desc1: str, desc2: str, stack: list[str], t: dict, kind: str = "") -> str:
    dark = t["bg"] == "#0d1117"
    mode_tag = "dark" if dark else "light"
    acc = {"sentinel": "#f43f5e", "face": "#38bdf8", "procpulse": "#f59e0b", "klu": "#34d399"}.get(kind, t["accent2"])
    ui_bg = "#0d1320" if dark else "#ffffff"
    chips = []
    cx = 22
    for s in stack:
        cw = len(s) * 6.8 + 15
        chips.append(
            f'  <rect x="{cx:.1f}" y="128" width="{cw:.1f}" height="21" rx="10.5" fill="{t["chip_bg"]}" stroke="{acc}" stroke-opacity="0.32" stroke-width="0.9"/>'
            f'<text x="{cx + cw/2:.1f}" y="142" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{t["text"]}">{html.escape(s)}</text>'
        )
        cx += cw + 6

    preview = ""
    if kind == "sentinel":
        preview = (
            f'  <g transform="translate(292, 18)">'
            f'<rect width="104" height="58" rx="8" fill="{ui_bg}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<polyline points="8,44 22,40 34,42 46,24 58,36 72,14 84,30 96,26" fill="none" stroke="{acc}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="72" cy="14" r="3" fill="{acc}"/>'
            f'<text x="8" y="16" font-family="{MONO}" font-size="8" font-weight="700" fill="{acc}">BLOCKED</text>'
            f'</g>'
        )
    elif kind == "face":
        preview = (
            f'  <g transform="translate(292, 18)">'
            f'<rect width="104" height="58" rx="8" fill="{ui_bg}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="28" y="8" width="48" height="36" rx="4" fill="none" stroke="{acc}" stroke-width="1.3" stroke-dasharray="3,2"/>'
            f'<circle cx="43" cy="22" r="2" fill="{acc}"/>'
            f'<circle cx="61" cy="22" r="2" fill="{acc}"/>'
            f'<path d="M44 33 Q52 39 60 33" fill="none" stroke="{acc}" stroke-width="1.4"/>'
            f'<text x="52" y="53" text-anchor="middle" font-family="{MONO}" font-size="8" font-weight="700" fill="{acc}">HAPPY 94%</text>'
            f'</g>'
        )
    elif kind == "procpulse":
        bars = [(10, 26, "#34d399"), (24, 18, "#34d399"), (38, 32, "#38bdf8"), (52, 42, acc), (66, 22, "#34d399"), (80, 14, "#34d399")]
        b_svg = "".join(f'<rect x="{bx}" y="{48-bh}" width="9" height="{bh}" rx="2" fill="{bc}"/>' for bx, bh, bc in bars)
        preview = (
            f'  <g transform="translate(292, 18)">'
            f'<rect width="104" height="58" rx="8" fill="{ui_bg}" stroke="{t["border"]}" stroke-width="1"/>'
            f'{b_svg}'
            f'<text x="52" y="13" text-anchor="middle" font-family="{MONO}" font-size="7.5" font-weight="700" fill="{acc}">CPU ANOMALY</text>'
            f'</g>'
        )
    elif kind == "klu":
        preview = (
            f'  <g transform="translate(292, 18)">'
            f'<rect width="104" height="58" rx="8" fill="{ui_bg}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<rect x="8" y="10" width="88" height="16" rx="4" fill="{acc}" fill-opacity="0.16"/>'
            f'<text x="14" y="21" font-family="{MONO}" font-size="8" font-weight="700" fill="{acc}">LIVE · 10:00 OS</text>'
            f'<text x="8" y="40" font-family="{MONO}" font-size="8" fill="{t["muted"]}">11:00  DBMS Lab</text>'
            f'<text x="8" y="51" font-family="{MONO}" font-size="8" font-weight="700" fill="{t["text"]}">ATTEND: 87%</text>'
            f'</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416 168" width="416" height="168">
  <defs>
    <clipPath id="clip-{kind}-{mode_tag}">
      <rect width="416" height="168" rx="12"/>
    </clipPath>
    <linearGradient id="bg-{kind}-{mode_tag}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{acc}" stop-opacity="{ "0.14" if dark else "0.09" }"/>
    </linearGradient>
    <radialGradient id="glow-{kind}-{mode_tag}" cx="84%" cy="28%" r="48%">
      <stop offset="0%" stop-color="{acc}" stop-opacity="{ "0.24" if dark else "0.16" }"/>
      <stop offset="100%" stop-color="{t["card"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots-{kind}-{mode_tag}" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{acc}" opacity="{ "0.18" if dark else "0.14" }"/>
    </pattern>
  </defs>
  <g clip-path="url(#clip-{kind}-{mode_tag})">
    <rect width="416" height="168" fill="{t["card"]}"/>
    <rect width="416" height="168" fill="url(#bg-{kind}-{mode_tag})"/>
    <rect width="416" height="168" fill="url(#dots-{kind}-{mode_tag})"/>
    <rect width="416" height="168" fill="url(#glow-{kind}-{mode_tag})"/>
    <rect x="0" y="0" width="5" height="168" fill="{acc}"/>
    <text x="22" y="34" font-family="{FONT}" font-size="18" font-weight="800" fill="{t["text"]}">{html.escape(title)}</text>
    <text x="22" y="53" font-family="{MONO}" font-size="10" font-weight="700" fill="{acc}">{html.escape(tag.upper())}</text>
    <text x="22" y="84" font-family="{FONT}" font-size="12.5" fill="{t["muted"]}">{html.escape(desc1)}</text>
    <text x="22" y="103" font-family="{FONT}" font-size="12.5" fill="{t["muted"]}">{html.escape(desc2)}</text>
{preview}
{chr(10).join(chips)}
  </g>
  <rect x="0.75" y="0.75" width="414.5" height="166.5" rx="12" fill="none" stroke="{acc}" stroke-opacity="{ "0.35" if dark else "0.28" }" stroke-width="1.2"/>
</svg>'''


def make_info_card(title: str, rows: list[tuple[str, str]], t: dict) -> str:
    dark = t["bg"] == "#0d1117"
    mode_tag = "dark" if dark else "light"
    colors = ["#34d399", "#38bdf8", "#818cf8", "#fb923c"] if dark else ["#059669", "#0284c7", "#4f46e5", "#ea580c"]
    bar_c = colors[0] if "reach" in title.lower() else colors[2]
    lines = []
    for i, (k, v) in enumerate(rows):
        y = 70 + i * 31
        c = colors[i % len(colors)]
        lines.append(
            f'  <rect x="22" y="{y-16}" width="78" height="22" rx="6" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-opacity="0.35" stroke-width="0.9"/>'
            f'  <text x="61" y="{y-1}" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{c}">{html.escape(k)}</text>'
            f'  <text x="112" y="{y-1}" font-family="{FONT}" font-size="12.5" font-weight="500" fill="{t["text"]}">{html.escape(v)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416 190" width="416" height="190">
  <defs>
    <clipPath id="info-clip-{mode_tag}-{bar_c[1:]}">
      <rect width="416" height="190" rx="12"/>
    </clipPath>
    <linearGradient id="info-bg-{mode_tag}-{bar_c[1:]}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{bar_c}" stop-opacity="{ "0.14" if dark else "0.09" }"/>
    </linearGradient>
    <radialGradient id="info-glow-{mode_tag}-{bar_c[1:]}" cx="88%" cy="22%" r="50%">
      <stop offset="0%" stop-color="{bar_c}" stop-opacity="{ "0.22" if dark else "0.14" }"/>
      <stop offset="100%" stop-color="{t["card"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="info-dots-{mode_tag}-{bar_c[1:]}" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{bar_c}" opacity="{ "0.18" if dark else "0.14" }"/>
    </pattern>
  </defs>
  <g clip-path="url(#info-clip-{mode_tag}-{bar_c[1:]})">
    <rect width="416" height="190" fill="{t["card"]}"/>
    <rect width="416" height="190" fill="url(#info-bg-{mode_tag}-{bar_c[1:]})"/>
    <rect width="416" height="190" fill="url(#info-dots-{mode_tag}-{bar_c[1:]})"/>
    <rect width="416" height="190" fill="url(#info-glow-{mode_tag}-{bar_c[1:]})"/>
    <rect x="0" y="0" width="5" height="190" fill="{bar_c}"/>
    <circle cx="28" cy="30" r="4" fill="{bar_c}">
      <animate attributeName="opacity" values="0.45;1;0.45" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="40" y="35" font-family="{FONT}" font-size="16" font-weight="800" fill="{t["text"]}">{html.escape(title)}</text>
{chr(10).join(lines)}
  </g>
  <rect x="0.75" y="0.75" width="414.5" height="188.5" rx="12" fill="none" stroke="{bar_c}" stroke-opacity="{ "0.35" if dark else "0.28" }" stroke-width="1.2"/>
</svg>'''


def make_metrics(mode: str, t: dict) -> str:
    langs = [
        ("Python", 34, t["accent"]),
        ("TypeScript", 24, t["accent3"]),
        ("JavaScript", 22, t["accent2"]),
        ("HTML / CSS", 12, "#bf8700" if mode == "light" else "#d29922"),
        ("Java / C#", 8, "#cf222e" if mode == "light" else "#ff7b72"),
    ]
    bar_x, bar_y, bar_w, bar_h = 28, 108, 804, 16
    segs = []
    cur = bar_x
    for name, pct, col in langs:
        w = (pct / 100) * bar_w
        segs.append(f'  <rect x="{cur:.1f}" y="{bar_y}" width="{max(w - 2, 4):.1f}" height="{bar_h}" rx="3" fill="{col}"/>')
        cur += w

    legend = []
    for i, (name, pct, col) in enumerate(langs):
        lx = 28 + i * 162
        legend.append(
            f'  <circle cx="{lx+5}" cy="146" r="4.5" fill="{col}"/>'
            f'<text x="{lx+16}" y="150" font-family="{MONO}" font-size="11.5" fill="{t["text"]}">{html.escape(name)}</text>'
            f'<text x="{lx+106}" y="150" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{pct}%</text>'
        )

    stats = [
        (f'{DATA["public_repos"]}', "PUBLIC REPOS"),
        (f'{DATA["original_repos"]}', "ORIGINAL REPOS"),
        (f"{TOTAL_PRS}", "MERGED PRS"),
        (f"{len(MERGED_PRS)}", "OSS PROJECTS"),
    ]
    boxes = []
    for i, (val, lbl) in enumerate(stats):
        bx = 28 + i * 204
        boxes.append(
            f'  <rect x="{bx}" y="38" width="188" height="54" rx="8" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{bx+14}" y="66" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["text"]}">{html.escape(val)}</text>'
            f'<text x="{bx+14}" y="82" font-family="{MONO}" font-size="9.5" fill="{t["muted"]}" letter-spacing="0.8">{lbl}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 172" width="860" height="172">
  <defs>
    <clipPath id="met-clip-{mode}">
      <rect width="860" height="172" rx="12"/>
    </clipPath>
    <linearGradient id="met-bg-{mode}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{t["accent3"]}" stop-opacity="{ "0.14" if mode == "dark" else "0.09" }"/>
    </linearGradient>
    <radialGradient id="met-glow-{mode}" cx="82%" cy="28%" r="44%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{ "0.20" if mode == "dark" else "0.13" }"/>
      <stop offset="100%" stop-color="{t["card"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="met-dots-{mode}" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{t["accent3"]}" opacity="{ "0.18" if mode == "dark" else "0.14" }"/>
    </pattern>
  </defs>
  <g clip-path="url(#met-clip-{mode})">
    <rect width="860" height="172" fill="{t["card"]}"/>
    <rect width="860" height="172" fill="url(#met-bg-{mode})"/>
    <rect width="860" height="172" fill="url(#met-dots-{mode})"/>
    <rect width="860" height="172" fill="url(#met-glow-{mode})"/>
    <rect x="0" y="0" width="5" height="172" fill="{t["accent3"]}"/>
    <text x="28" y="26" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["muted"]}" letter-spacing="0.8">GITHUB METRICS  ·  SNAPSHOT &amp; LANGUAGE MIX</text>
{chr(10).join(boxes)}
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" fill="{t["bar_bg"]}"/>
{chr(10).join(segs)}
{chr(10).join(legend)}
  </g>
  <rect x="0.75" y="0.75" width="858.5" height="170.5" rx="12" fill="none" stroke="{t["accent3"]}" stroke-opacity="0.35" stroke-width="1.2"/>
</svg>'''


def make_rag_visual(mode: str, t: dict) -> str:
    # Signature visual: embedding grid -> top-K retrieval -> cited answer
    cells = []
    for r in range(4):
        for c in range(8):
            x = 266 + c * 22
            y = 52 + r * 22
            hot = (r, c) in {(1, 2), (2, 5), (0, 6)}
            fill = t["accent"] if hot else t["chip_bg"]
            op = "0.95" if hot else "0.6"
            pulse = (
                f'<animate attributeName="opacity" values="0.5;1;0.5" dur="{1.8 + (r+c)*0.2:.1f}s" repeatCount="indefinite"/>'
                if hot else ""
            )
            cells.append(f'  <rect x="{x}" y="{y}" width="17" height="17" rx="3" fill="{fill}" opacity="{op}">{pulse}</rect>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 162" width="860" height="162">
  <defs>
    <clipPath id="rag-clip-{mode}">
      <rect width="860" height="162" rx="12"/>
    </clipPath>
    <linearGradient id="rag-bg-{mode}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="{ "0.14" if mode == "dark" else "0.09" }"/>
    </linearGradient>
    <radialGradient id="rag-glow-{mode}" cx="78%" cy="50%" r="42%">
      <stop offset="0%" stop-color="{t["accent2"]}" stop-opacity="{ "0.20" if mode == "dark" else "0.14" }"/>
      <stop offset="100%" stop-color="{t["card"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="rag-dots-{mode}" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{t["accent"]}" opacity="{ "0.18" if mode == "dark" else "0.14" }"/>
    </pattern>
  </defs>
  <g clip-path="url(#rag-clip-{mode})">
    <rect width="860" height="162" fill="{t["card"]}"/>
    <rect width="860" height="162" fill="url(#rag-bg-{mode})"/>
    <rect width="860" height="162" fill="url(#rag-dots-{mode})"/>
    <rect width="860" height="162" fill="url(#rag-glow-{mode})"/>
    <rect x="0" y="0" width="5" height="162" fill="{t["accent"]}"/>
    <text x="28" y="28" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["muted"]}" letter-spacing="0.8">INSIDE NYAYASEARCH  ·  HOW A LEGAL QUESTION BECOMES A CITED ANSWER</text>
    <rect x="28" y="52" width="194" height="86" rx="9" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>
    <text x="42" y="76" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["accent"]}">1 · QUERY</text>
    <text x="42" y="98" font-family="{FONT}" font-size="12.5" fill="{t["text"]}">"Article 21 right to</text>
    <text x="42" y="116" font-family="{FONT}" font-size="12.5" fill="{t["text"]}">privacy precedent?"</text>
    <path d="M226 95 H258" stroke="{t["muted"]}" stroke-width="1.5" stroke-dasharray="3,2"/>
    <polygon points="256,91 262,95 256,99" fill="{t["muted"]}"/>
{chr(10).join(cells)}
    <text x="266" y="148" font-family="{MONO}" font-size="10" fill="{t["muted"]}">2 · CHROMADB VECTOR SEARCH (TOP-K)</text>
    <path d="M446 95 H478" stroke="{t["muted"]}" stroke-width="1.5" stroke-dasharray="3,2"/>
    <polygon points="476,91 482,95 476,99" fill="{t["muted"]}"/>
    <rect x="486" y="52" width="346" height="86" rx="9" fill="{t["bg"]}" stroke="{t["accent2"]}" stroke-width="1.2"/>
    <text x="502" y="76" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["accent2"]}">3 · GROUNDED ANSWER (OLLAMA / GEMINI)</text>
    <text x="502" y="98" font-family="{FONT}" font-size="12.5" fill="{t["text"]}">Summarized with exact cited Supreme Court</text>
    <text x="502" y="116" font-family="{FONT}" font-size="12.5" fill="{t["muted"]}">judgments — no hallucinated case numbers.</text>
  </g>
  <rect x="0.75" y="0.75" width="858.5" height="160.5" rx="12" fill="none" stroke="{t["accent"]}" stroke-opacity="0.35" stroke-width="1.2"/>
</svg>'''


def make_impact(mode: str, t: dict) -> str:
    rows = [
        ("NyayaSearch", "raw court PDFs", "cited RAG answers"),
        ("KLU Timetable", "manual portal clicks", "live Chrome extension"),
        ("Face Reaction", "static image demos", "real-time ONNX webcam"),
        ("SentinelAPI", "blind API traffic", "live threat rate-limiter"),
    ]
    items = []
    for i, (proj, before, after) in enumerate(rows):
        y = 66 + i * 32
        items.append(
            f'  <text x="28" y="{y}" font-family="{MONO}" font-size="12" font-weight="700" fill="{t["text"]}">{html.escape(proj)}</text>'
            f'<rect x="172" y="{y-15}" width="214" height="22" rx="6" fill="{t["chip_bg"]}"/>'
            f'<text x="279" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{html.escape(before)}</text>'
            f'<text x="414" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["accent"]}">→</text>'
            f'<rect x="442" y="{y-15}" width="390" height="22" rx="6" fill="{t["bg"]}" stroke="{t["accent2"]}" stroke-width="1"/>'
            f'<text x="637" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{t["accent2"]}">{html.escape(after)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 184" width="860" height="184">
  <defs>
    <clipPath id="imp-clip-{mode}">
      <rect width="860" height="184" rx="12"/>
    </clipPath>
    <linearGradient id="imp-bg-{mode}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{t["card"]}"/>
      <stop offset="100%" stop-color="{t["accent2"]}" stop-opacity="{ "0.14" if mode == "dark" else "0.09" }"/>
    </linearGradient>
    <radialGradient id="imp-glow-{mode}" cx="85%" cy="35%" r="44%">
      <stop offset="0%" stop-color="{t["accent2"]}" stop-opacity="{ "0.20" if mode == "dark" else "0.13" }"/>
      <stop offset="100%" stop-color="{t["card"]}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="imp-dots-{mode}" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{t["accent2"]}" opacity="{ "0.18" if mode == "dark" else "0.14" }"/>
    </pattern>
  </defs>
  <g clip-path="url(#imp-clip-{mode})">
    <rect width="860" height="184" fill="{t["card"]}"/>
    <rect width="860" height="184" fill="url(#imp-bg-{mode})"/>
    <rect width="860" height="184" fill="url(#imp-dots-{mode})"/>
    <rect width="860" height="184" fill="url(#imp-glow-{mode})"/>
    <rect x="0" y="0" width="5" height="184" fill="{t["accent2"]}"/>
    <text x="28" y="30" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["muted"]}" letter-spacing="0.8">BEFORE &amp; AFTER  ·  PROBLEMS I TURNED INTO WORKING TOOLS</text>
{chr(10).join(items)}
  </g>
  <rect x="0.75" y="0.75" width="858.5" height="182.5" rx="12" fill="none" stroke="{t["accent2"]}" stroke-opacity="0.35" stroke-width="1.2"/>
</svg>'''


def make_strip(mode: str, t: dict) -> str:
    dark = mode == "dark"
    bg = "#090c12" if dark else "#f6f8fa"
    border = "#1e293b" if dark else "#d0d7de"
    c1 = "#34d399" if dark else "#059669"
    c2 = "#38bdf8" if dark else "#0284c7"
    c3 = "#818cf8" if dark else "#4f46e5"
    txt = "#f1f5f9" if dark else "#0f172a"
    muted = "#94a3b8" if dark else "#475569"
    bars = []
    for i in range(12):
        col = [c1, c2, c3][i % 3]
        h1 = 10 + (i * 5) % 14
        h2 = 24 + (i * 7) % 22
        y1 = 44 - h1 / 2
        y2 = 44 - h2 / 2
        dur = 1.0 + (i % 5) * 0.25
        bars.append(
            f'  <rect x="{26 + i * 13}" y="{y1:.1f}" width="4.5" height="{h1}" rx="2.2" fill="{col}" opacity="0.88">'
            f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y1:.1f};{y2:.1f};{y1:.1f}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 88" width="860" height="88">
  <defs>
    <clipPath id="strip-clip-{mode}">
      <rect width="860" height="88" rx="12"/>
    </clipPath>
    <linearGradient id="strip-sweep-{mode}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c1}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{c2}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{c3}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="strip-glow-{mode}" cx="86%" cy="50%" r="36%">
      <stop offset="0%" stop-color="{c1}" stop-opacity="{ "0.20" if dark else "0.14" }"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <g clip-path="url(#strip-clip-{mode})">
    <rect width="860" height="88" fill="{bg}"/>
    <rect width="860" height="88" fill="url(#strip-glow-{mode})"/>
    <rect x="-280" y="0" width="280" height="3" fill="url(#strip-sweep-{mode})">
      <animate attributeName="x" values="-280;860" dur="3.2s" repeatCount="indefinite"/>
    </rect>
{chr(10).join(bars)}
    <text x="206" y="38" font-family="{MONO}" font-size="13" font-weight="700" fill="{c1}">$</text>
    <text x="222" y="38" font-family="{MONO}" font-size="13" font-weight="600" fill="{txt}">git commit -m "build something worth starring"</text>
    <rect x="614" y="26" width="7" height="15" rx="1" fill="{c2}">
      <animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/>
    </rect>
    <text x="206" y="62" font-family="{FONT}" font-size="13" fill="{muted}">Thanks for scrolling — drop a ⭐ if something sparked an idea.</text>
    <g transform="translate(736, 44)">
      <ellipse cx="0" cy="0" rx="22" ry="8" fill="none" stroke="{c1}" stroke-width="1.4" opacity="0.85">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="4s" repeatCount="indefinite"/>
      </ellipse>
      <ellipse cx="0" cy="0" rx="22" ry="8" fill="none" stroke="{c3}" stroke-width="1.2" opacity="0.7">
        <animateTransform attributeName="transform" type="rotate" from="90" to="450" dur="5.5s" repeatCount="indefinite"/>
      </ellipse>
      <circle cx="0" cy="0" r="3.5" fill="{c2}"/>
    </g>
    <text x="838" y="48" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{muted}">EOF</text>
  </g>
  <rect x="0.75" y="0.75" width="858.5" height="86.5" rx="12" fill="none" stroke="{c1}" stroke-opacity="0.32" stroke-width="1.2"/>
</svg>'''


for mode, t in THEMES.items():
    write_svg(f"banner-{mode}.svg", make_banner(mode, t))
    write_svg(f"link-linkedin-{mode}.svg", make_pill("LinkedIn", mode, t, 118, "linkedin", "#38bdf8" if mode == "dark" else "#0284c7"))
    write_svg(f"link-email-{mode}.svg", make_pill("Email", mode, t, 102, "email", "#fb923c" if mode == "dark" else "#ea580c"))
    write_svg(f"link-oss-{mode}.svg", make_pill("Merged PRs", mode, t, 136, "pr", "#818cf8" if mode == "dark" else "#4f46e5"))
    write_svg(f"link-portfolio-{mode}.svg", make_pill("Portfolio", mode, t, 122, "globe", "#34d399" if mode == "dark" else "#059669"))
    write_svg(f"link-resume-{mode}.svg", make_pill("Resume", mode, t, 114, "resume", "#f472b6" if mode == "dark" else "#db2777"))
    write_svg(f"link-hf-{mode}.svg", make_pill("Hugging Face", mode, t, 144, "hf", "#fbbf24" if mode == "dark" else "#d97706"))
    write_svg(f"tally-{mode}.svg", make_tally(mode, t))
    write_svg(f"pipeline-{mode}.svg", make_pipeline(mode, t))
    write_svg(
        f"card-nyaya-{mode}.svg",
        make_hero_card(
            "NyayaSearch",
            "RAG · Legal-Tech",
            "Indian Supreme Court RAG Explorer with cited source cases — search judgments",
            "in plain English using local or cloud LLMs instead of digging through raw PDFs.",
            ["FastAPI", "ChromaDB", "Ollama", "Gemini", "React", "Supabase"],
            t,
        ),
    )
    write_svg(
        f"card-sentinel-{mode}.svg",
        make_card(
            "SentinelAPI",
            "Security · Live",
            "Intelligent API rate-limiter, threat detector",
            "and real-time traffic simulator dashboard.",
            ["Node.js", "Socket.IO", "SQLite", "React"],
            t,
            "sentinel",
        ),
    )
    write_svg(
        f"card-face-{mode}.svg",
        make_card(
            "Face Reaction",
            "CV · ONNX",
            "Real-time face emotion detection from a live",
            "webcam using YuNet, FERPlus, and ViT.",
            ["Python", "ONNX Runtime", "OpenCV"],
            t,
            "face",
        ),
    )
    write_svg(
        f"card-procpulse-{mode}.svg",
        make_card(
            "ProcPulse AI",
            "Systems · ML",
            "Watches a Linux system live and flags unusual",
            "processes before they eat your machine.",
            ["Python", "FastAPI", "scikit-learn"],
            t,
            "procpulse",
        ),
    )
    write_svg(
        f"card-klu-{mode}.svg",
        make_card(
            "KLU Timetable",
            "Chrome Ext",
            "Shows subject names, live classes, and",
            "attendance percentage right in your browser.",
            ["JavaScript", "HTML/CSS", "MV3"],
            t,
            "klu",
        ),
    )
    write_svg(
        f"tools-{mode}.svg",
        make_info_card(
            "What I reach for",
            [
                ("LANGS", "Python, Java, TypeScript, JS, Dart, C#"),
                ("WEB", "React, FastAPI, Node.js, Tailwind, Vite"),
                ("AI / CV", "ChromaDB, Gemini, Ollama, ONNX, OpenCV"),
                ("DATA", "PostgreSQL, Supabase, SQLite, Firebase"),
            ],
            t,
        ),
    )
    write_svg(
        f"now-{mode}.svg",
        make_info_card(
            "Right now · CSE life",
            [
                ("DEGREE", "B.Tech CSE · India"),
                ("BUILDING", "RAG apps, API security & student tools"),
                ("RECENT", "Wasm-trace, Hisaably, glowblock"),
                ("OPEN TO", "Collabs, internships & cool OSS issues"),
            ],
            t,
        ),
    )
    write_svg(f"metrics-{mode}.svg", make_metrics(mode, t))
    write_svg(f"rag-visual-{mode}.svg", make_rag_visual(mode, t))
    write_svg(f"impact-{mode}.svg", make_impact(mode, t))
    write_svg(f"strip-{mode}.svg", make_strip(mode, t))

print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG assets in {ASSETS}")
