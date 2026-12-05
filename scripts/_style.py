"""Shared palette, embedded fonts and SVG helpers for the profile assets (dark editorial)."""
import base64, os

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "assets")

BG, PANEL, LINE = "#08080a", "#0e0e11", "#24242a"
BONE, MUTE, DIM = "#ece6d8", "#8a857c", "#4a4740"
AMBER = "#d1a04a"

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
