"""Builds the static animated SVGs for the profile README: Hollywoo Noir.
Rain-soaked night city, neon signage, wet reflections. Run:  python scripts/build_assets.py
"""
import os, random, sys
from xml.sax.saxutils import escape as esc

sys.path.insert(0, os.path.dirname(__file__))
from _style import *  # noqa: E402,F401


def svg_open(w, h, label, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<style>{fonts()}{BASE_CSS}{NEON_CSS}{css}</style><defs>{GRAIN}{NEON}'
            f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="8"/></clipPath></defs><g clip-path="url(#frame)">')


def close(w, h, g=.08):
    return f'<rect width="{w}" height="{h}" filter="url(#grain)" opacity="{g}"/><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="none" stroke="{LINE}"/></g></svg>'


def rain(w, h, n, seed, op=(.12, .4)):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x, y = r.randint(0, w + 80), r.randint(-h, h)
        dur = r.uniform(.55, 1.1)
        out += (f'<line x1="{x}" y1="{y}" x2="{x-5}" y2="{y+r.randint(16,30)}" stroke="{CYAN}" stroke-opacity="{r.uniform(*op):.2f}" stroke-width="1">'
                f'<animateTransform attributeName="transform" type="translate" from="0 -{h}" to="-70 {h}" dur="{dur:.2f}s" begin="-{r.uniform(0,dur):.2f}s" repeatCount="indefinite"/></line>')
    return out


def skyline(w, base, seed, color, hmin, hmax, windows=True, lit=AMBER):
    r = random.Random(seed)
    x, out, win = -20, "", ""
    while x < w + 20:
        bw, top = r.randint(40, 110), r.randint(hmin, hmax)
        out += f'<rect x="{x}" y="{top}" width="{bw}" height="{base-top}" fill="{color}"/>'
        if r.random() < .25:
            out += f'<rect x="{x + bw//2 - 1}" y="{top - r.randint(14,40)}" width="2" height="40" fill="{color}"/>'
        if windows:
            for wx in range(x + 8, x + bw - 10, 14):
                for wy in range(top + 10, base - 12, 20):
                    if r.random() < .16:
                        a = r.choice([".9;.9;.9;0;.9", ".0;.8;.8;.8;0", ".7;.7;0;0;.7", ".9;.9;.9;.9;.9"])
                        win += (f'<rect x="{wx}" y="{wy}" width="6" height="9" fill="{lit}">'
                                f'<animate attributeName="opacity" values="{a}" dur="{r.randint(7,19)}s" begin="-{r.randint(0,19)}s" repeatCount="indefinite"/></rect>')
        x += bw + r.randint(0, 6)
    return out + win


# ------------------------------------------------------------------ masthead
def masthead():
    W, H = 1200, 620
    css = """
.far{animation:pan 140s linear infinite}.near{animation:pan 80s linear infinite}
@keyframes pan{to{transform:translateX(-1200px)}}
.fog{animation:fog 30s ease-in-out infinite alternate}@keyframes fog{to{transform:translateX(-260px)}}
.car{animation:car 7s linear infinite}.car2{animation:car2 11s 3s linear infinite}
@keyframes car{from{transform:translateX(-300px)}to{transform:translateX(1500px)}}
@keyframes car2{from{transform:translateX(1500px)}to{transform:translateX(-300px)}}
.flash{animation:flash 13s 5s infinite}@keyframes flash{0%,100%{opacity:0}1%{opacity:.35}2%{opacity:0}3%{opacity:.22}5%{opacity:0}}
.ripple{animation:rip 4s ease-in-out infinite}@keyframes rip{50%{transform:translateX(-8px) scaleY(1.04)}}
.beam{transform-origin:980px 470px;animation:beam 12s ease-in-out infinite alternate}@keyframes beam{from{transform:rotate(-24deg)}to{transform:rotate(20deg)}}
"""
    name = (f'<text x="600" y="{{y}}" text-anchor="middle" font-family="{SANS}" font-size="132" font-weight="900" letter-spacing="-4" '
            f'fill="#ff8fb4">ASHARIB KHAN</text>')
    svg = svg_open(W, H, "Asharib Khan, in neon over a rainy city at night: builds for crowds, capital and machines", css)
    svg += f'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060d"/><stop offset=".55" stop-color="#12163a"/><stop offset=".82" stop-color="#2b1a45"/><stop offset="1" stop-color="#3d1f4a"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0c18"/><stop offset="1" stop-color="#030409"/></linearGradient>
<filter id="wave"><feTurbulence type="turbulence" baseFrequency=".006 .11" numOctaves="2" seed="5">
<animate attributeName="baseFrequency" values=".006 .11;.009 .15;.006 .11" dur="5s" repeatCount="indefinite"/></feTurbulence><feDisplacementMap in="SourceGraphic" scale="18"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="22"/></filter><filter id="streak"><feGaussianBlur stdDeviation="3 1"/></filter>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<g class="fog" opacity=".35" filter="url(#soft)"><ellipse cx="400" cy="380" rx="520" ry="40" fill="{VIOLET}"/><ellipse cx="1100" cy="400" rx="420" ry="34" fill="{PINK}" opacity=".5"/></g>
<g class="beam" opacity=".08"><path d="M980 470 L900 0 L1060 0 Z" fill="{CYAN}"/></g>
<g class="far" opacity=".9">{skyline(W, 470, 11, "#0d1129", 300, 400, True, "#c79a52")}<g transform="translate(1200 0)">{skyline(W, 470, 11, "#0d1129", 300, 400, True, "#c79a52")}</g></g>
<g class="near">{skyline(W, 470, 23, "#060813", 360, 440)}<g transform="translate(1200 0)">{skyline(W, 470, 23, "#060813", 360, 440)}</g></g>
<rect y="470" width="{W}" height="{H-470}" fill="url(#road)"/>
<g opacity=".2"><g class="on"><g class="ripple" filter="url(#wave)"><g transform="translate(0 940) scale(1 -1)" filter="url(#neon)">{name.format(y=462)}</g></g></g></g>
<line x1="0" y1="470" x2="{W}" y2="470" stroke="{PINK}" stroke-opacity=".25"/>
<g class="car" filter="url(#streak)"><rect x="0" y="548" width="90" height="3" fill="{AMBER}"/><rect x="-140" y="551" width="60" height="2" fill="{AMBER}" opacity=".5"/></g>
<g class="car2" filter="url(#streak)"><rect x="0" y="575" width="80" height="3" fill="{PINK}"/><rect x="110" y="577" width="50" height="2" fill="{PINK}" opacity=".5"/></g>
<g class="on" filter="url(#neon)">{name.format(y=300)}</g>
<g class="on" style="animation-delay:.9s,4s" filter="url(#neon)"><text x="600" y="362" text-anchor="middle" font-family="{SERIF}" font-size="40" fill="{CYAN}">builds for crowds, capital &amp; machines</text></g>
<g class="r" style="animation-delay:1.6s">
<text x="44" y="50" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}" letter-spacing="3">KARACHI <tspan fill="{PINK}">·</tspan> 02:14 AM <tspan fill="{PINK}">·</tspan> STILL SHIPPING</text>
<text x="{W-44}" y="50" text-anchor="end" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}" letter-spacing="3">FOUNDER YEEZUS <tspan fill="{PINK}">/</tspan> AI ENG FLYRANK <tspan fill="{PINK}">/</tspan> FINTECH FAST</text></g>
{rain(W, H, 170, 4)}
<rect class="flash" width="{W}" height="{H}" fill="#cfe6ff"/>
''' + close(W, H, .09)
    save("masthead.svg", svg)


# ------------------------------------------------------------------ section heading (a neon sign)
def heading(slug, title, sub, color):
    W, H = 1200, 110
    svg = svg_open(W, H, title)
    svg += f'''<rect width="{W}" height="{H}" fill="{BG}"/>
<g opacity=".5">{skyline(W, H, hash(slug) % 97, "#0b0e1c", 40, 90, True, "#8a6a35")}</g>
<rect width="{W}" height="{H}" fill="{BG}" opacity=".55"/>
<g class="on" filter="url(#neon)"><text x="40" y="70" font-family="{SERIF}" font-size="56" fill="{color}">{esc(title)}</text></g>
<text class="r" style="animation-delay:.6s" x="{W-40}" y="66" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="500" fill="{MUTE}" letter-spacing="3">{esc(sub)}</text>
{rain(W, H, 40, hash(slug) % 31, (.08, .25))}
''' + close(W, H)
    save(f"h-{slug}.svg", svg)


# ------------------------------------------------------------------ project cards
def card(n, cat, title, line, note, stack, status, glow):
    W, H = 600, 250
    scol = {"LIVE": PINK, "OPEN SOURCE": CYAN, "PRIVATE": MUTE}[status]
    per = 2 * (W + H) - 16
    css = f""".run{{stroke-dasharray:180 {per};animation:run 6s linear infinite}}@keyframes run{{to{{stroke-dashoffset:-{per + 180}}}}}
.big{{animation:big 1.6s cubic-bezier(.16,1,.3,1) both}}@keyframes big{{from{{opacity:0;transform:translateY(30px)}}to{{opacity:1;transform:none}}}}
.drip{{animation:drip 3.5s ease-in infinite}}@keyframes drip{{0%{{transform:translateY(-40px);opacity:0}}20%{{opacity:.7}}100%{{transform:translateY(300px);opacity:0}}}}"""
    r = random.Random(n)
    drips = "".join(f'<line class="drip" style="animation-delay:-{r.uniform(0,3.5):.2f}s;animation-duration:{r.uniform(2.5,5):.1f}s" x1="{r.randint(10,W-10)}" y1="0" x2="{r.randint(10,W-10)}" y2="0" stroke="{CYAN}" stroke-opacity=".25"/>' for _ in range(0))
    streaks = "".join(f'<line class="drip" style="animation-delay:-{r.uniform(0,4):.2f}s;animation-duration:{r.uniform(2.6,4.8):.1f}s" x1="{x}" y1="0" x2="{x}" y2="{r.randint(14,34)}" stroke="{CYAN}" stroke-opacity=".35"/>' for x in [r.randint(8, W-8) for _ in range(16)])
    svg = svg_open(W, H, f"{title}: {line}", css)
    svg += f'''<radialGradient id="lamp" cx=".85" cy=".1" r=".9"><stop offset="0" stop-color="{glow}" stop-opacity=".28"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>
<rect width="{W}" height="{H}" fill="{PANEL}"/><rect width="{W}" height="{H}" fill="url(#lamp)"><animate attributeName="opacity" values=".7;1;.8;1;.7" dur="6s" repeatCount="indefinite"/></rect>
<g opacity=".55">{skyline(W, H, n * 7, "#080b17", 150, 215, True, "#7d6233")}</g>
<g class="big"><text x="{W-22}" y="{H-24}" text-anchor="end" font-family="{SANS}" font-size="160" font-weight="900" fill="none" stroke="{glow}" stroke-opacity=".22" stroke-width="1.5" letter-spacing="-6">{n:02d}</text></g>
{streaks}
<g class="r" style="animation-delay:.05s">
<text x="28" y="40" font-family="{MONO}" font-size="12" font-weight="500" fill="{glow}" letter-spacing="2.5">{n:02d}<tspan fill="{MUTE}">  /  {esc(cat)}</tspan></text>
<circle class="{"pulse" if status == "LIVE" else ""}" cx="{W - 28 - len(status) * 9.3 - 10:.0f}" cy="36" r="3.5" fill="{scol}"/>
<text x="{W-28}" y="40" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="500" fill="{scol}" letter-spacing="2">{status}</text></g>
<g class="on" style="animation-delay:{.2 + n*.15:.2f}s,{3 + n:.0f}s" ><text x="26" y="102" font-family="{SANS}" font-size="44" font-weight="900" fill="{BONE}" letter-spacing="-1.5">{esc(title)}</text></g>
<text class="r" style="animation-delay:.35s" x="28" y="140" font-family="{SERIF}" font-size="25" fill="{BONE}">{esc(line)}</text>
<text class="r" style="animation-delay:.45s" x="28" y="174" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{AMBER}" letter-spacing="1">{esc(note)}</text>
<text class="r" style="animation-delay:.55s" x="28" y="224" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}" letter-spacing="1.5">{esc(stack)}</text>
<rect x="8" y="8" width="{W-16}" height="{H-16}" rx="6" fill="none" stroke="{glow}" stroke-opacity=".18"/>
<rect class="run" x="8" y="8" width="{W-16}" height="{H-16}" rx="6" fill="none" stroke="{glow}" stroke-width="2" filter="url(#neon)"/>
{drips}''' + close(W, H, .07)
    save(f"p{n}.svg", svg)


# ------------------------------------------------------------------ stack ticker
def stack():
    W, H = 1200, 140
    a = ["TYPESCRIPT", "PYTHON", "C#", "C++", "JAVA", "SQL", "PL/SQL", "NEXT.JS", "REACT", "TAILWIND", "THREE.JS", "REMOTION"]
    b = ["FastAPI", "Flask", "ASP.NET", "Supabase", "Postgres", "Oracle 19c", "Expo", "Unity", "OpenCV", "Claude API", "Cloudflare", "Vercel"]
    row = lambda items, c, s: "".join(f'<tspan fill="{c}">{esc(i)}</tspan><tspan fill="{s}">  /  </tspan>' for i in items)
    css = """.a{animation:a 50s linear infinite}@keyframes a{to{transform:translateX(-50%)}}
.b{animation:b 58s linear infinite}@keyframes b{from{transform:translateX(-50%)}to{transform:none}}"""
    r1, r2 = row(a, "#ffe0ec", PINK), row(b, CYAN, MUTE)
    svg = svg_open(W, H, "Stack: " + ", ".join(a + b), css)
    svg += f'''<rect width="{W}" height="{H}" fill="{PANEL}"/>
<g opacity=".45">{skyline(W, H, 5, "#080b17", 70, 120, True, "#7d6233")}</g>
<g class="a" filter="url(#neon)"><text x="0" y="62" font-family="{SANS}" font-size="38" font-weight="900" letter-spacing="-.5">{r1}{r1}{r1}{r1}</text></g>
<g class="b"><text x="0" y="114" font-family="{SERIF}" font-size="38">{r2}{r2}{r2}{r2}</text></g>
<linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset=".08" stop-color="{PANEL}" stop-opacity="0"/><stop offset=".92" stop-color="{PANEL}" stop-opacity="0"/><stop offset="1" stop-color="{PANEL}"/></linearGradient>
<rect width="{W}" height="{H}" fill="url(#fl)"/>{rain(W, H, 50, 9, (.08, .25))}''' + close(W, H, .06)
    save("stack.svg", svg)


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
        y, d = 40 + i * RH, .1 + i * .08
        out += (f'<g class="r" style="animation-delay:{d:.2f}s">'
                f'<text x="48" y="{y+36}" font-family="{SANS}" font-size="22" font-weight="900" fill="{BONE}" letter-spacing="-.4">{esc(role)}</text>'
                f'<text x="470" y="{y+36}" font-family="{SERIF}" font-size="24" fill="{MUTE}">{esc(org)}</text>'
                + (f'<g class="on" style="animation-delay:{1 + i*.2:.1f}s,{4+i}s" filter="url(#neon)"><text x="{W-150}" y="{y+34}" text-anchor="end" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{PINK}" letter-spacing="2">{tag}</text></g>' if tag else "")
                + f'<text x="{W-48}" y="{y+34}" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="500" fill="{CYAN}" letter-spacing="1.5">{esc(yr)}</text></g>'
                f'<line class="draw" style="animation-delay:{d:.2f}s" x1="48" y1="{y+RH}" x2="{W-48}" y2="{y+RH}" stroke="{LINE}"/>')
    yb = 40 + RH * len(rows) + 42
    out += (f'<text class="f" style="animation-delay:.8s" x="48" y="{yb}" font-family="{MONO}" font-size="11.5" font-weight="500" fill="{MUTE}" letter-spacing="1.5">'
            f'CERTIFIED <tspan fill="{PINK}">/</tspan> AI ENGINEER FOR DEVELOPERS (DATACAMP) <tspan fill="{PINK}">/</tspan> SOFTWARE ENGINEER, SQL ADVANCED (HACKERRANK) <tspan fill="{PINK}">/</tspan> CIP (OPSWAT)</text>')
    svg = svg_open(W, H, "Roles and recognition")
    svg += f'<rect width="{W}" height="{H}" fill="{PANEL}"/>{out}' + close(W, H, .06)
    save("record.svg", svg)


# ------------------------------------------------------------------ footer
def footer():
    W, H = 1200, 320
    credits = ["CREATED BY ASHARIB KHAN", "STUDIO  YEEZUS", "FILMED ON LOCATION  KARACHI", "FAST-NUCES  ·  BS FINTECH",
               "HAND-WRITTEN SVG  ·  NO TEMPLATES", "RAIN  BY PYTHON"]
    roll = "".join(f'<text x="{W-48}" y="{i*34}" text-anchor="end" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}" letter-spacing="2.5">{esc(c)}</text>' for i, c in enumerate(credits))
    total = len(credits) * 34
    css = f""".roll{{animation:roll 16s -6s linear infinite}}@keyframes roll{{from{{transform:translateY(240px)}}to{{transform:translateY(-{total}px)}}}}
.near{{animation:pan 90s linear infinite}}@keyframes pan{{to{{transform:translateX(-1200px)}}}}"""
    svg = svg_open(W, H, "They don't build like us.", css)
    svg += f'''<linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060d"/><stop offset="1" stop-color="#241736"/></linearGradient>
<rect width="{W}" height="{H}" fill="url(#s)"/>
<g class="near" opacity=".9">{skyline(W, H, 41, "#05070f", 230, 290)}<g transform="translate(1200 0)">{skyline(W, H, 41, "#05070f", 230, 290)}</g></g>
<g class="on" filter="url(#neon)"><text x="48" y="120" font-family="{SERIF}" font-size="70" fill="#ffe0ec">They don't build</text></g>
<g class="on" style="animation-delay:.7s,6s" filter="url(#neon)"><text x="48" y="192" font-family="{SERIF}" font-size="70" fill="{PINK}">like us.</text></g>
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".55" stop-color="#fff"/><stop offset=".7" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fd)"/></mask>
<g mask="url(#m)"><g class="roll">{roll}</g></g>
{rain(W, H, 80, 13)}''' + close(W, H, .09)
    save("footer.svg", svg)


PROJECTS = [
    ("FINTECH · AI", "Fiona", "An AI finance team for small businesses.",
     "★ FINTECHATHON '26 · INTL TRACK · TSINGHUA PBCSF × WEBANK", "PYTHON · NEXT.JS · CLAUDE", "OPEN SOURCE", PINK),
    ("MOBILITY", "BAAZ", "Pakistan-wide rides, carpools, safety first.",
     "WOMEN-ONLY SANCTUARY MODE · INTERCITY · LOGISTICS", "EXPO · NEXT.JS · SUPABASE", "PRIVATE", CYAN),
    ("LIVE EVENT", "Battle of the Brands", "Event site, live voting, command deck.",
     "★ RAN LIVE AT FAST-NUCES · LOAD-TESTED ON CAMPUS WI-FI", "NEXT.JS · POSTGRES · TYPESCRIPT", "PRIVATE", AMBER),
    ("TRADE · TRUST", "SOST Corridor", "Read the receipt. Seal it. Prove it.",
     "KASHGAR → KHUNJERAB → SOST · URDU · ENGLISH · CHINESE", "TYPESCRIPT · FASTAPI · PWA", "PRIVATE", "#a98bff"),
    ("EVENT PLATFORM", "Chai Connect", "Four apps, one ACM-W night.",
     "STUDENT SITE · LIVE DISPLAY · PHOTO DROP · GAME DESK", "NEXT.JS · SUPABASE · TURBOREPO", "LIVE", PINK),
    ("AI COPILOT", "Type 19c", "Ask Oracle 19c in plain English.",
     "NATURAL LANGUAGE → GROUNDED SQL · ENTERPRISE DATA", "ORACLE 19C · PL/SQL · PYTHON", "OPEN SOURCE", CYAN),
]

if __name__ == "__main__":
    keep = {"stats.svg", "now.svg", "board.svg"}
    for f in os.listdir(OUT):
        if f.endswith(".svg") and f not in keep:
            os.remove(os.path.join(OUT, f))
    masthead()
    for slug, t, s, c in [("work", "Selected work", "SIX, NOT SIXTY", PINK), ("files", "Case files", "OPEN ANY DRAWER", CYAN),
                          ("now", "Now building", "LIVE FROM MY COMMITS", AMBER), ("play", "Play me", "YOU'RE X · MY BOT IS O", PINK),
                          ("stack", "The toolkit", "WHAT IT'S ALL BUILT WITH", CYAN), ("numbers", "By the numbers", "REFRESHED EVERY 6 HOURS", AMBER),
                          ("record", "On the record", "ROLES & RECOGNITION", "#a98bff"), ("guestbook", "Guestbook", "LEAVE A MARK", PINK)]:
        heading(slug, t, s, c)
    for i, p in enumerate(PROJECTS, 1):
        card(i, *p)
    stack()
    record()
    footer()
