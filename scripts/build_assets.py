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
    pts = [
        (680, 48), (728, 30), (776, 52), (812, 98),
        (778, 146), (724, 154), (674, 120), (734, 92),
    ]
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0),
        (0, 7), (1, 7), (2, 7), (4, 7), (5, 7), (6, 7),
    ]
    lines = "\n".join(
        f'  <line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="{t["accent"]}" stroke-opacity="0.30" stroke-width="1.2"/>'
        for a, b in edges
    )
    dots = "\n".join(
        f'  <circle cx="{x}" cy="{y}" r="{3.2 if i != 7 else 5.0}" fill="{[t["accent"], t["accent2"], t["accent3"]][i % 3]}">'
        f'<animate attributeName="opacity" values="0.4;1;0.4" dur="{2.4 + (i % 4) * 0.6:.1f}s" repeatCount="indefinite"/></circle>'
        for i, (x, y) in enumerate(pts)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 192" width="860" height="192">
  <rect width="860" height="192" rx="14" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <g opacity="0.55">
    <path d="M0 48 H860 M0 96 H860 M0 144 H860" stroke="{t["grid"]}" stroke-width="1"/>
  </g>
{lines}
{dots}
  <rect x="40" y="34" width="10" height="10" rx="5" fill="{t["accent2"]}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.0s" repeatCount="indefinite"/>
  </rect>
  <text x="58" y="43" font-family="{MONO}" font-size="11.5" fill="{t["accent"]}" letter-spacing="1.2">{html.escape(DATA["location"].upper())}  ·  {html.escape(DATA["role"].upper())}</text>
  <text x="40" y="96" font-family="{FONT}" font-size="42" font-weight="700" fill="{t["text"]}" letter-spacing="-0.8">{html.escape(DATA["name"])}</text>
  <text x="40" y="130" font-family="{FONT}" font-size="16" fill="{t["muted"]}">{html.escape(DATA["tagline"])}</text>
  <text x="40" y="160" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">@{DATA["handle"]}  ·  {TOTAL_PRS} merged PRs  ·  {DATA["original_repos"]} original repos  ·  {DATA["public_repos"]} public repos</text>
</svg>'''


def make_pill(label: str, mode: str, t: dict, width: int = 112) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 36" width="{width}" height="36">
  <rect x="0.75" y="0.75" width="{width-1.5}" height="34.5" rx="17" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <text x="{width/2}" y="22.5" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="600" fill="{t["text"]}">{html.escape(label)}</text>
</svg>'''


def make_tally(mode: str, t: dict) -> str:
    bar_x, bar_y, bar_w, bar_h = 32, 68, 796, 22
    segments = []
    cur = bar_x
    for i, (repo, cnt) in enumerate(MERGED_PRS):
        w = (cnt / TOTAL_PRS) * bar_w
        c = t["bar_colors"][i % len(t["bar_colors"])]
        segments.append(f'  <rect x="{cur:.1f}" y="{bar_y}" width="{max(w - 1.5, 4):.1f}" height="{bar_h}" rx="3" fill="{c}"/>')
        cur += w

    legend_items = []
    for i, (repo, cnt) in enumerate(MERGED_PRS):
        col = i % 4
        row = i // 4
        lx = 32 + col * 202
        ly = 118 + row * 26
        c = t["bar_colors"][i % len(t["bar_colors"])]
        short = repo if len(repo) <= 22 else repo[:21] + "…"
        legend_items.append(
            f'  <rect x="{lx}" y="{ly-10}" width="10" height="10" rx="2" fill="{c}"/>'
            f'<text x="{lx+16}" y="{ly-1}" font-family="{MONO}" font-size="11.5" fill="{t["text"]}">{html.escape(short)}</text>'
            f'<text x="{lx+184}" y="{ly-1}" text-anchor="end" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["muted"]}">{cnt}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 170" width="860" height="170">
  <rect width="860" height="170" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <text x="32" y="36" font-family="{FONT}" font-size="18" font-weight="700" fill="{t["text"]}">{TOTAL_PRS} pull requests merged into {len(MERGED_PRS)} projects</text>
  <text x="32" y="54" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">Auto-updated weekly via GitHub Actions · sorted by merged count</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" fill="{t["bar_bg"]}"/>
{chr(10).join(segments)}
{chr(10).join(legend_items)}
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
    chips = []
    cx = 32
    for s in stack:
        cw = len(s) * 7.2 + 18
        chips.append(
            f'  <rect x="{cx:.1f}" y="124" width="{cw:.1f}" height="24" rx="12" fill="{t["chip_bg"]}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<text x="{cx + cw/2:.1f}" y="140" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{t["text"]}">{html.escape(s)}</text>'
        )
        cx += cw + 8
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 168" width="860" height="168">
  <rect width="860" height="168" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <rect x="0" y="0" width="6" height="168" rx="3" fill="{t["accent"]}"/>
  <text x="32" y="42" font-family="{FONT}" font-size="22" font-weight="700" fill="{t["text"]}">{html.escape(title)}</text>
  <text x="828" y="40" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t["accent"]}">{html.escape(tag)}</text>
  <text x="32" y="74" font-family="{FONT}" font-size="14.5" fill="{t["muted"]}">{html.escape(desc1)}</text>
  <text x="32" y="96" font-family="{FONT}" font-size="14.5" fill="{t["muted"]}">{html.escape(desc2)}</text>
{chr(10).join(chips)}
</svg>'''


def make_card(title: str, tag: str, desc1: str, desc2: str, stack: list[str], t: dict) -> str:
    chips = []
    cx = 22
    for s in stack:
        cw = len(s) * 6.9 + 16
        chips.append(
            f'  <rect x="{cx:.1f}" y="114" width="{cw:.1f}" height="22" rx="11" fill="{t["chip_bg"]}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<text x="{cx + cw/2:.1f}" y="129" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{t["text"]}">{html.escape(s)}</text>'
        )
        cx += cw + 6
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416 154" width="416" height="154">
  <rect width="416" height="154" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <text x="22" y="36" font-family="{FONT}" font-size="17" font-weight="700" fill="{t["text"]}">{html.escape(title)}</text>
  <text x="394" y="35" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{t["accent2"]}">{html.escape(tag)}</text>
  <text x="22" y="66" font-family="{FONT}" font-size="13" fill="{t["muted"]}">{html.escape(desc1)}</text>
  <text x="22" y="86" font-family="{FONT}" font-size="13" fill="{t["muted"]}">{html.escape(desc2)}</text>
{chr(10).join(chips)}
</svg>'''


def make_info_card(title: str, rows: list[tuple[str, str]], t: dict) -> str:
    lines = []
    for i, (k, v) in enumerate(rows):
        y = 66 + i * 28
        lines.append(
            f'  <text x="22" y="{y}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["accent"]}">{html.escape(k)}</text>'
            f'<text x="108" y="{y}" font-family="{FONT}" font-size="12.5" fill="{t["text"]}">{html.escape(v)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416 176" width="416" height="176">
  <rect width="416" height="176" rx="12" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.2"/>
  <text x="22" y="36" font-family="{FONT}" font-size="16" font-weight="700" fill="{t["text"]}">{html.escape(title)}</text>
{chr(10).join(lines)}
</svg>'''


def make_strip(mode: str, t: dict) -> str:
    bars = []
    for i in range(43):
        x = i * 20 + 6
        h = 8 + ((i * 7) % 18)
        y = (32 - h) / 2
        c = [t["accent"], t["accent2"], t["accent3"]][i % 3]
        bars.append(
            f'  <rect x="{x}" y="{y:.1f}" width="6" height="{h}" rx="3" fill="{c}" opacity="0.55">'
            f'<animate attributeName="opacity" values="0.25;0.9;0.25" dur="{2.2 + (i % 5) * 0.5:.1f}s" repeatCount="indefinite"/></rect>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 32" width="860" height="32">
{chr(10).join(bars)}
</svg>'''


for mode, t in THEMES.items():
    write_svg(f"banner-{mode}.svg", make_banner(mode, t))
    write_svg(f"link-linkedin-{mode}.svg", make_pill("LinkedIn", mode, t, 108))
    write_svg(f"link-email-{mode}.svg", make_pill("Email", mode, t, 90))
    write_svg(f"link-oss-{mode}.svg", make_pill("Merged PRs", mode, t, 118))
    write_svg(f"link-portfolio-{mode}.svg", make_pill("Portfolio", mode, t, 106))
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
                ("DEGREE", "B.Tech CSE · Vijayawada, India"),
                ("BUILDING", "RAG apps, API security & student tools"),
                ("RECENT", "Wasm-trace, Hisaably, glowblock"),
                ("OPEN TO", "Collabs, internships & cool OSS issues"),
            ],
            t,
        ),
    )
    write_svg(f"strip-{mode}.svg", make_strip(mode, t))

print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG assets in {ASSETS}")
