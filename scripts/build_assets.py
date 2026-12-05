"""Builds the animated SVGs for the profile README (dark editorial system).
Run:  python scripts/build_assets.py
"""
import os, sys
from xml.sax.saxutils import escape as esc

sys.path.insert(0, os.path.dirname(__file__))
from _style import *  # noqa: E402,F401


def svg_open(w, h, label, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<style>{fonts()}{BASE_CSS}{css}</style><defs>{GRAIN}'
            f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="6"/></clipPath></defs><g clip-path="url(#frame)">')


def grain(w, h, o=.07):
    return f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity="{o}"/>'


# ------------------------------------------------------------------ header
def header():
    W, H = 1200, 640
    cols = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{LINE}" stroke-width="1" opacity=".55"/>' for x in range(100, W, 100))
    info = [("NOW", "Frontend AI Engineer", "FlyRank AI"),
            ("STUDIO", "Founder, YEEZUS", "software & product"),
            ("SCHOOL", "BS FinTech", "FAST-NUCES Karachi"),
            ("RECOGNITION", "Star Performer ×2", "DevDay '26 · PROCOM '26")]
    grid = ""
    for i, (k, v, s) in enumerate(info):
        x = 48 + i * 282
        d = 1.0 + i * .1
        grid += (f'<g class="r" style="animation-delay:{d:.2f}s">'
                 f'<text x="{x}" y="500" font-family="{MONO}" font-size="12" font-weight="500" fill="{AMBER}" letter-spacing="2.5">{k}</text>'
                 f'<text x="{x}" y="530" font-family="{SANS}" font-size="21" font-weight="500" fill="{BONE}">{esc(v)}</text>'
                 f'<text x="{x}" y="554" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}">{esc(s)}</text></g>')
        if i:
            grid += f'<line class="f" style="animation-delay:{d:.2f}s" x1="{x - 20}" y1="482" x2="{x - 20}" y2="562" stroke="{LINE}"/>'
    words = ["FIONA", "BAAZ", "BATTLE OF THE BRANDS", "SOST SMART CORRIDOR", "CHAI CONNECT", "TYPE 19C",
             "NEXT.JS", "PYTHON", "ORACLE 19C", "FASTAPI", "SUPABASE", "CLAUDE API"]
    seq = "".join(f'<tspan fill="{MUTE}">{esc(w)}</tspan><tspan fill="{AMBER}">  /  </tspan>' for w in words)
    css = """
.mask1{animation:up 1.1s .25s cubic-bezier(.16,1,.3,1) both}
.mask2{animation:up 1.1s .45s cubic-bezier(.16,1,.3,1) both}
@keyframes up{from{transform:translateY(230px)}to{transform:none}}
.sheen{transform:translateX(-500px);animation:sheen 7s 2s ease-in-out infinite both}
@keyframes sheen{0%{transform:translateX(-500px) skewX(-18deg)}55%,100%{transform:translateX(1700px) skewX(-18deg)}}
.tick{animation:tick 40s linear infinite}@keyframes tick{to{transform:translateX(-50%)}}
.cursor{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
"""
    svg = svg_open(W, H, "Asharib Khan: builds for crowds, capital and machines", css)
    svg += f'''<rect width="{W}" height="{H}" fill="{BG}"/>
<radialGradient id="glow" cx=".78" cy=".2" r=".7"><stop offset="0" stop-color="{AMBER}" stop-opacity=".13"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
<rect width="{W}" height="{H}" fill="url(#glow)"><animate attributeName="opacity" values=".7;1;.7" dur="8s" repeatCount="indefinite"/></rect>
<g class="f">{cols}</g>
<g class="r" style="animation-delay:.05s">
<text x="48" y="54" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{BONE}" letter-spacing="2.5">ASHARIB KHAN<tspan fill="{MUTE}">  —  SELECTED WORK 2024–2026</tspan></text>
<circle class="pulse" cx="{W - 280}" cy="50" r="4" fill="{AMBER}"/>
<text x="{W - 48}" y="54" text-anchor="end" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}" letter-spacing="2.5">SHIPPING FROM KARACHI</text></g>
<line class="draw" x1="48" y1="76" x2="{W - 48}" y2="76" stroke="{LINE}" stroke-width="1"/>
<svg x="0" y="96" width="{W}" height="196" overflow="hidden"><g class="mask1">
<text x="40" y="180" font-family="{SANS}" font-size="232" font-weight="900" fill="{BONE}" letter-spacing="-11">ASHARIB</text></g></svg>
<svg x="0" y="268" width="{W}" height="196" overflow="hidden"><g class="mask2">
<text x="40" y="180" font-family="{SANS}" font-size="232" font-weight="900" fill="{BONE}" letter-spacing="-11">KHAN</text></g></svg>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset=".5" stop-color="{AMBER}" stop-opacity=".22"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>
<rect class="sheen" x="0" y="90" width="260" height="380" fill="url(#sh)" style="mix-blend-mode:screen"/>
<g class="r" style="animation-delay:.8s">
<text x="{W - 48}" y="372" text-anchor="end" font-family="{SERIF}" font-size="46" fill="{AMBER}">builds for crowds,</text>
<text x="{W - 48}" y="420" text-anchor="end" font-family="{SERIF}" font-size="46" fill="{BONE}">capital &amp; machines<tspan class="cursor" fill="{AMBER}">.</tspan></text></g>
<line class="draw" style="animation-delay:.9s" x1="48" y1="470" x2="{W - 48}" y2="470" stroke="{AMBER}" stroke-width="1.5"/>
{grid}
<rect x="0" y="590" width="{W}" height="50" fill="{PANEL}"/><line x1="0" y1="590" x2="{W}" y2="590" stroke="{LINE}"/>
<g class="tick"><text x="0" y="621" font-family="{MONO}" font-size="13" font-weight="500" letter-spacing="2.5">{seq}{seq}{seq}{seq}</text></g>
{grain(W, H, .09)}
</g></svg>'''
    save("masthead.svg", svg)


# ------------------------------------------------------------------ section heading
def heading(slug, title, sub):
    W, H = 1200, 96
    svg = svg_open(W, H, title)
    svg += f'''<rect width="{W}" height="{H}" fill="{BG}"/>{grain(W, H, .08)}<rect class="r" x="28" y="40" width="10" height="10" fill="{AMBER}"/>
<text class="r" style="animation-delay:.1s" x="52" y="58" font-family="{SERIF}" font-size="50" fill="{BONE}">{esc(title)}</text>
<text class="r" style="animation-delay:.3s" x="{W - 28}" y="54" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="500" fill="{MUTE}" letter-spacing="2.5">{esc(sub)}</text>
<line class="draw" style="animation-delay:.15s" x1="28" y1="78" x2="{W - 28}" y2="78" stroke="{LINE}" stroke-width="1.5"/>
<line class="draw" style="animation-delay:.35s" x1="28" y1="78" x2="208" y2="78" stroke="{AMBER}" stroke-width="2"/>
</g></svg>'''
    save(f"h-{slug}.svg", svg)


# ------------------------------------------------------------------ project cards
def card(n, cat, title, line, note, stack, status):
    W, H = 600, 250
    live = status == "LIVE"
    scol = AMBER if live else (BONE if status == "OPEN SOURCE" else MUTE)
    css = """.sheen{transform:translateX(-300px);animation:sheen 6s 1.4s ease-in-out infinite both}
@keyframes sheen{0%{transform:translateX(-300px) skewX(-18deg)}60%,100%{transform:translateX(900px) skewX(-18deg)}}
.big{animation:big 1.4s cubic-bezier(.16,1,.3,1) both}@keyframes big{from{opacity:0;transform:translateX(40px)}to{opacity:1;transform:none}}"""
    svg = svg_open(W, H, f"{title}: {line}", css)
    svg += f'''<rect width="{W}" height="{H}" fill="{PANEL}"/>
<text class="big" x="{W - 18}" y="{H - 22}" text-anchor="end" font-family="{SANS}" font-size="170" font-weight="900" fill="none" stroke="{LINE}" stroke-width="1.5" letter-spacing="-8">{n:02d}</text>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".045"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<rect class="sheen" x="0" y="-30" width="160" height="{H + 60}" fill="url(#sh)"/>
<g class="r" style="animation-delay:.05s">
<text x="28" y="40" font-family="{MONO}" font-size="12" font-weight="500" fill="{AMBER}" letter-spacing="2">{n:02d}<tspan fill="{MUTE}">  /  {esc(cat)}</tspan></text>
<circle class="{"pulse" if live else ""}" cx="{W - 28 - len(status) * 9.2 - 10:.0f}" cy="36" r="3.5" fill="{scol}"/>
<text x="{W - 28}" y="40" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="500" fill="{scol}" letter-spacing="2">{status}</text></g>
<text class="r" style="animation-delay:.15s" x="26" y="100" font-family="{SANS}" font-size="44" font-weight="900" fill="{BONE}" letter-spacing="-1.5">{esc(title)}</text>
<text class="r" style="animation-delay:.25s" x="28" y="138" font-family="{SERIF}" font-size="25" fill="{BONE}" opacity=".82">{esc(line)}</text>
<text class="r" style="animation-delay:.35s" x="28" y="172" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{AMBER}" letter-spacing="1">{esc(note)}</text>
<line class="draw" style="animation-delay:.3s" x1="28" y1="196" x2="{W - 28}" y2="196" stroke="{LINE}"/>
<text class="r" style="animation-delay:.45s" x="28" y="224" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}" letter-spacing="1.5">{esc(stack)}</text>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="6" fill="none" stroke="{LINE}"/>
<path class="draw" style="animation-delay:.2s" d="M1 25 V1 H25 M{W - 25} 1 H{W - 1} V25 M{W - 1} {H - 25} V{H - 1} H{W - 25} M25 {H - 1} H1 V{H - 25}" fill="none" stroke="{AMBER}" stroke-width="2"/>
{grain(W, H, .06)}
</g></svg>'''
    save(f"p{n}.svg", svg)


# ------------------------------------------------------------------ stack ticker
def stack():
    W, H = 1200, 132
    a = ["TYPESCRIPT", "PYTHON", "C#", "C++", "JAVA", "SQL", "PL/SQL", "NEXT.JS", "REACT", "TAILWIND", "THREE.JS", "REMOTION"]
    b = ["FastAPI", "Flask", "ASP.NET", "Supabase", "Postgres", "Oracle 19c", "Expo", "Unity", "OpenCV", "Claude API", "Cloudflare", "Vercel"]
    row = lambda items, c: "".join(f'<tspan fill="{c}">{esc(i)}</tspan><tspan fill="{AMBER}">  /  </tspan>' for i in items)
    css = """.a{animation:a 50s linear infinite}@keyframes a{to{transform:translateX(-50%)}}
.b{animation:b 56s linear infinite}@keyframes b{from{transform:translateX(-50%)}to{transform:none}}"""
    r1, r2 = row(a, BONE), row(b, MUTE)
    svg = svg_open(W, H, "Stack: " + ", ".join(a + b), css)
    svg += f'''<rect width="{W}" height="{H}" fill="{PANEL}"/>
<g class="a"><text x="0" y="58" font-family="{SANS}" font-size="36" font-weight="900" letter-spacing="-.5">{r1}{r1}{r1}{r1}</text></g>
<g class="b"><text x="0" y="108" font-family="{SERIF}" font-size="38">{r2}{r2}{r2}{r2}</text></g>
<linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset=".07" stop-color="{PANEL}" stop-opacity="0"/><stop offset=".93" stop-color="{PANEL}" stop-opacity="0"/><stop offset="1" stop-color="{PANEL}"/></linearGradient>
<rect width="{W}" height="{H}" fill="url(#fl)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="6" fill="none" stroke="{LINE}"/>
{grain(W, H, .06)}
</g></svg>'''
    save("stack.svg", svg)


# ------------------------------------------------------------------ footer
def footer():
    W, H = 1200, 260
    credits = ["CREATED BY ASHARIB KHAN", "STUDIO  YEEZUS", "KARACHI, PAKISTAN", "FAST-NUCES  ·  BS FINTECH",
               "BUILT IN HAND-WRITTEN SVG", "NO TEMPLATES USED"]
    roll = "".join(f'<text x="{W - 48}" y="{i * 34}" text-anchor="end" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}" letter-spacing="2.5">{esc(c)}</text>' for i, c in enumerate(credits))
    total = len(credits) * 34
    css = f""".roll{{animation:roll 16s -6s linear infinite}}@keyframes roll{{from{{transform:translateY({H}px)}}to{{transform:translateY(-{total}px)}}}}"""
    svg = svg_open(W, H, "They don't build like us. Asharib Khan, Karachi.", css)
    svg += f'''<rect width="{W}" height="{H}" fill="{BG}"/>
<radialGradient id="g2" cx=".2" cy="1" r=".8"><stop offset="0" stop-color="{AMBER}" stop-opacity=".12"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
<rect width="{W}" height="{H}" fill="url(#g2)"/>
<text class="r" x="46" y="112" font-family="{SERIF}" font-size="64" fill="{BONE}">They don't build</text>
<text class="r" style="animation-delay:.25s" x="46" y="176" font-family="{SERIF}" font-size="64" fill="{AMBER}">like us.</text>
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".25" stop-color="#fff"/><stop offset=".7" stop-color="#fff"/><stop offset=".82" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fd)"/></mask>
<g mask="url(#m)"><g class="roll">{roll}</g></g>
<line class="draw" x1="48" y1="216" x2="{W - 48}" y2="216" stroke="{LINE}"/>
<text class="f" style="animation-delay:.6s" x="48" y="240" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{DIM}" letter-spacing="2.5">© 2026 ASHARIB KHAN</text>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="6" fill="none" stroke="{LINE}"/>
{grain(W, H, .09)}
</g></svg>'''
    save("footer.svg", svg)


# ------------------------------------------------------------------ record
def record():
    rows = [("Frontend AI Engineer Intern", "FlyRank AI", "2026 →", ""),
            ("Founder & Principal Engineer", "YEEZUS", "2024 →", ""),
            ("Campus Ambassador", "RaqamPay · FAST-NUCES", "2026 →", ""),
            ("TechOps", "ACM FAST Karachi", "2025 →", ""),
            ("Deputy TechOps", "ACM DevDay '26", "2026", "★ STAR PERFORMER"),
            ("Guest Representative", "PROCOM '26", "2026", "★ STAR PERFORMER"),
            ("Fiona, competition entry", "FinTechathon '26 · Tsinghua PBCSF × WeBank", "2026", "INTL TRACK")]
    W, RH = 1200, 58
    H = 40 + RH * len(rows) + 70
    out = ""
    for i, (role, org, yr, tag) in enumerate(rows):
        y = 40 + i * RH
        d = .1 + i * .08
        out += (f'<g class="r" style="animation-delay:{d:.2f}s">'
                f'<text x="48" y="{y + 36}" font-family="{SANS}" font-size="22" font-weight="900" fill="{BONE}" letter-spacing="-.4">{esc(role)}</text>'
                f'<text x="470" y="{y + 36}" font-family="{SERIF}" font-size="24" fill="{MUTE}">{esc(org)}</text>'
                + (f'<text x="{W - 150}" y="{y + 34}" text-anchor="end" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{AMBER}" letter-spacing="2">{tag}</text>' if tag else "")
                + f'<text x="{W - 48}" y="{y + 34}" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="500" fill="{BONE}" letter-spacing="1.5">{esc(yr)}</text></g>'
                f'<line class="draw" style="animation-delay:{d:.2f}s" x1="48" y1="{y + RH}" x2="{W - 48}" y2="{y + RH}" stroke="{LINE}"/>')
    yb = 40 + RH * len(rows) + 42
    out += (f'<text class="f" style="animation-delay:.8s" x="48" y="{yb}" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{MUTE}" letter-spacing="1.5">'
            f'CERTIFIED <tspan fill="{AMBER}">/</tspan> AI ENGINEER FOR DEVELOPERS (DATACAMP) <tspan fill="{AMBER}">/</tspan> SOFTWARE ENGINEER, SQL ADVANCED (HACKERRANK) <tspan fill="{AMBER}">/</tspan> CIP (OPSWAT)</text>')
    svg = svg_open(W, H, "Roles and recognition")
    svg += f'<rect width="{W}" height="{H}" fill="{PANEL}"/>{out}<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="6" fill="none" stroke="{LINE}"/>{grain(W, H, .06)}</g></svg>'
    save("record.svg", svg)


PROJECTS = [
    ("FINTECH · AI", "Fiona", "An AI finance team for small businesses.",
     "★ FINTECHATHON '26 · INTL TRACK · TSINGHUA PBCSF × WEBANK", "PYTHON · NEXT.JS · CLAUDE", "OPEN SOURCE"),
    ("MOBILITY", "BAAZ", "Pakistan-wide rides, carpools, safety first.",
     "WOMEN-ONLY SANCTUARY MODE · INTERCITY · LOGISTICS", "EXPO · NEXT.JS · SUPABASE", "PRIVATE"),
    ("LIVE EVENT", "Battle of the Brands", "Event site, live voting, command deck.",
     "★ RAN LIVE AT FAST-NUCES · LOAD-TESTED ON CAMPUS WI-FI", "NEXT.JS · POSTGRES · TYPESCRIPT", "PRIVATE"),
    ("TRADE · TRUST", "SOST Corridor", "Read the receipt. Seal it. Prove it.",
     "KASHGAR → KHUNJERAB → SOST · URDU · ENGLISH · CHINESE", "TYPESCRIPT · FASTAPI · PWA", "PRIVATE"),
    ("EVENT PLATFORM", "Chai Connect", "Four apps, one ACM-W night.",
     "STUDENT SITE · LIVE DISPLAY · PHOTO DROP · GAME DESK", "NEXT.JS · SUPABASE · TURBOREPO", "LIVE"),
    ("AI COPILOT", "Type 19c", "Ask Oracle 19c in plain English.",
     "NATURAL LANGUAGE → GROUNDED SQL · ENTERPRISE DATA", "ORACLE 19C · PL/SQL · PYTHON", "OPEN SOURCE"),
]

if __name__ == "__main__":
    for f in os.listdir(OUT):
        if f.endswith(".svg") and f != "stats.svg":
            os.remove(os.path.join(OUT, f))
    header()
    heading("work", "Selected work", "SIX, NOT SIXTY")
    heading("stack", "The toolkit", "WHAT IT'S ALL BUILT WITH")
    heading("numbers", "By the numbers", "LIVE · REFRESHED EVERY 12 HOURS")
    heading("record", "On the record", "ROLES & RECOGNITION")
    for i, p in enumerate(PROJECTS, 1):
        card(i, *p)
    stack()
    record()
    footer()
