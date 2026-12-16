"""Baut die SVGs aus src/ nach assets/ und bettet die Schriften ein.

GitHub zeigt SVGs im README als Bild: fremde Schriften lädt es dort nicht.
Darum stehen Teko und IBM Plex Mono als data:-URI in jedem SVG.
Aufruf: python build.py
"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).parent
FONTS = {
    "Teko": ("teko-latin-wght.woff2", "300 700"),
    "Plex Mono": ("ibm-plex-mono-latin-400.woff2", "400"),
}


def font_css() -> str:
    rules = []
    for family, (file, weight) in FONTS.items():
        data = base64.b64encode((ROOT / "fonts" / file).read_bytes()).decode()
        rules.append(
            f"@font-face{{font-family:'{family}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}"
        )
    return "".join(rules)


# Projektkarten: nur öffentliche Repos (Entscheidung des Inhabers, 2026-12-16).
CARDS = [
    {
        "file": "card-pinterest-mcp.svg", "w": 1200,
        "kind": "OWN PROJECT", "lang": "TypeScript", "title": "pinterest-mcp",
        "desc": ["Multi-user MCP server for the Pinterest API v5.",
                 "Self-hosted with Docker, every user brings their own Pinterest account."],
        "tags": ["MCP", "DOCKER", "GHCR IMAGE", "SELF-HOSTED"],
    },
    {
        "file": "card-redamon.svg", "w": 590,
        "kind": "FORK", "lang": "Python", "title": "redamon",
        "desc": ["AI penetration testing framework:", "attack graph, Kali sandbox, approval gates."],
        "tags": ["AI PENTEST", "MCP"],
    },
    {
        "file": "card-artex.svg", "w": 590,
        "kind": "FORK", "lang": "Go", "title": "ARTEX",
        "desc": ["Autonomous AI pentest system,", "English translation of the upstream project."],
        "tags": ["AI PENTEST", "AGPL-3.0"],
    },
]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def card(c: dict) -> str:
    w, h = c["w"], 210
    desc = "".join(
        f'<text class="mono soft" x="32" y="{124 + i * 24}" font-size="15">{esc(line)}</text>'
        for i, line in enumerate(c["desc"])
    )
    tags, x = [], 32
    for t in c["tags"]:
        tw = len(t) * 7.8 + 20
        tags.append(
            f'<rect x="{x}" y="{h - 46}" width="{tw:.0f}" height="22" fill="none" '
            f'stroke="#8a7a54" stroke-opacity=".7"/>'
            f'<text class="mono dim" x="{x + 10}" y="{h - 30}" font-size="12" '
            f'letter-spacing="1">{esc(t)}</text>'
        )
        x += tw + 10
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{esc(c['title'])}</title><desc id="d">{esc(' '.join(c['desc']))}</desc>
<style>
/*FONTS*/
.mono{{font-family:'Plex Mono',ui-monospace,Consolas,monospace}}
.disp{{font-family:'Teko','Arial Narrow',sans-serif}}
.dim{{fill:#8a806a}}.soft{{fill:#c9bfa8}}.gold{{fill:#e3b25a}}
.edge{{transform-origin:left;animation:grow .9s ease .15s both}}
@keyframes grow{{from{{transform:scaleX(0)}}}}
@media (prefers-reduced-motion:reduce){{.edge{{animation:none}}}}
</style>
<defs><clipPath id="k"><rect width="{w}" height="{h}" rx="10"/></clipPath></defs>
<rect width="{w}" height="{h}" rx="10" fill="#12100c"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="#8a7a54" stroke-opacity=".5"/>
<rect class="edge" clip-path="url(#k)" x="0" y="0" width="{w}" height="3" fill="#e3b25a"/>
<g fill="none" stroke="#e3b25a" stroke-width="1.5"><path d="M{w - 34} 18H{w - 18}V34"/><path d="M{w - 18} {h - 34}V{h - 18}H{w - 34}"/></g>
<text class="mono dim" x="32" y="40" font-size="12" letter-spacing="2">{esc(c['kind'])}  <tspan class="gold">/</tspan>  {esc(c['lang'].upper())}</text>
<text class="disp gold" x="30" y="88" font-size="52" font-weight="500" letter-spacing="1">{esc(c['title'])}</text>
<text class="mono gold" x="{w - 32}" y="88" font-size="13" letter-spacing="2" text-anchor="end">VIEW REPO -&gt;</text>
{desc}
{''.join(tags)}
</svg>
"""


def main() -> None:
    css = font_css()
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    for c in CARDS:
        (ROOT / "src" / c["file"]).write_text(card(c), encoding="utf-8")
    for src in sorted((ROOT / "src").glob("*.svg")):
        text = src.read_text(encoding="utf-8")
        if "/*FONTS*/" not in text:
            raise SystemExit(f"{src.name}: Platzhalter /*FONTS*/ fehlt")
        (out / src.name).write_text(text.replace("/*FONTS*/", css), encoding="utf-8")
        print(f"{src.name:24} {len(text.encode()) / 1024:6.1f} KB -> "
              f"{(out / src.name).stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
