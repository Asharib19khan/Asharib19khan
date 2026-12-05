"""Shared palette, embedded fonts and SVG helpers for the profile assets (dark editorial)."""
import base64, os

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "assets")

BG, PANEL, LINE = "#06080f", "#0b0e1c", "#1d2340"
BONE, MUTE, DIM = "#e9ecf5", "#7c86a6", "#3b4260"
AMBER = "#f2b84b"          # lit windows
PINK, CYAN, VIOLET = "#ff4f8b", "#7fd3e6", "#6b4fa0"   # neon, rain, haze

NEON = """<filter id="neon" x="-20%" y="-60%" width="140%" height="220%">
<feGaussianBlur in="SourceGraphic" stdDeviation="1.6" result="a"/><feGaussianBlur in="SourceGraphic" stdDeviation="9" result="b"/>
<feComponentTransfer in="b" result="b2"><feFuncA type="linear" slope=".7"/></feComponentTransfer>
<feMerge><feMergeNode in="b2"/><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""

NEON_CSS = """
.on{animation:on 2.2s steps(1) both,buzz 11s 3s infinite}
@keyframes on{0%{opacity:.12}8%{opacity:1}10%{opacity:.12}22%{opacity:1}24%{opacity:.3}36%,100%{opacity:1}}
@keyframes buzz{0%,90%,100%{opacity:1}91%{opacity:.4}92.5%{opacity:1}94%{opacity:.55}95%{opacity:1}}
"""

SANS = "'IT','Inter Tight','Helvetica Neue',Arial,sans-serif"
SERIF = "'IS','Instrument Serif',Georgia,serif"
MONO = "'JB','JetBrains Mono',Consolas,monospace"


def _b64(name):
    with open(os.path.join(HERE, "fonts", name), "rb") as f:
        return base64.b64encode(f.read()).decode()


_FONTS = None


def fonts():
    """@font-face rules with the fonts inlined, so they render inside <img>."""
    global _FONTS
    if _FONTS is None:
        rules = [("IT", "intertight-900.woff2", 900), ("IT", "intertight-500.woff2", 500),
                 ("IS", "instrumentserif-italic.woff2", 400), ("JB", "jetbrainsmono-500.woff2", 500)]
        _FONTS = "".join(
            f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{_b64(fn)}) format('woff2')}}"
            for fam, fn, w in rules)
    return _FONTS


GRAIN = '''<filter id="grain" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="1" stitchTiles="stitch">
<animate attributeName="seed" values="1;2;3;4;5;6;7;8" dur=".8s" repeatCount="indefinite" calcMode="discrete"/></feTurbulence>
<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0"/></filter>'''

BASE_CSS = """
.r{opacity:0;animation:r .9s cubic-bezier(.16,1,.3,1) forwards}
@keyframes r{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.f{opacity:0;animation:f 1.2s ease forwards}@keyframes f{to{opacity:1}}
.draw{stroke-dasharray:1400;stroke-dashoffset:1400;animation:draw 1.8s cubic-bezier(.65,0,.35,1) forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.pulse{animation:pulse 2s ease-in-out infinite}@keyframes pulse{50%{opacity:.25}}
"""


def save(name, svg):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote", name, len(svg) // 1024, "KB")
