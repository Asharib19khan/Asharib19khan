"""Builds every animated SVG used by the profile README.

Run:  python scripts/build_assets.py
Palette: an original Hollywoo-sunset homage (dusty purple, coral, mustard, teal, cream).
"""
import os, random
from xml.sax.saxutils import escape as esc

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

NAVY, INDIGO, PLUM = "#12142b", "#262a5c", "#4a2c6d"
MAGENTA, CORAL, ORANGE = "#b8336a", "#ff6f61", "#ff9f43"
MUSTARD, TEAL, BLUE, CREAM = "#ffd166", "#2ec4b6", "#3a6ea5", "#fdf0d5"
DISPLAY = "'Arial Black','Arial Rounded MT Bold','Trebuchet MS',Arial,sans-serif"
BODY = "'Trebuchet MS','Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Courier New',monospace"


def save(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote", name, len(svg) // 1024, "KB")


def palm(x, y, s, delay, color=NAVY):
    """Palm silhouette whose crown sways from the trunk base."""
    fronds = ""
    for a in (-150, -120, -85, -55, -25, 10):
        fronds += (f'<path d="M0 0 q{40*s} {-18*s} {78*s} {6*s} q{-40*s} {-6*s} {-78*s} {-6*s}z" '
                   f'transform="rotate({a})"/>')
    return (f'<g transform="translate({x} {y})"><g class="sway" style="animation-delay:{delay}s">'
            f'<path d="M-{4*s} 0 q{10*s} {-90*s} {4*s} {-180*s} l{6*s} 0 q{4*s} {90*s} {4*s} {180*s}z" fill="{color}"/>'
            f'<g transform="translate({6*s} {-180*s})" fill="{color}">{fronds}</g></g></g>')


# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 560
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.randint(10, W-10)}" cy="{rnd.randint(10, 300)}" r="{rnd.choice([1,1.2,1.6,2])}" fill="{CREAM}">'
        f'<animate attributeName="opacity" values="0;0;{rnd.uniform(.5,1):.2f};{rnd.uniform(.2,.9):.2f};{rnd.uniform(.6,1):.2f};0;0" '
        f'keyTimes="0;.3;.42;.5;.58;.7;1" dur="18s" repeatCount="indefinite"/></circle>'
        for _ in range(70))
    sky = lambda vals: f'<animate attributeName="stop-color" values="{vals}" dur="18s" repeatCount="indefinite"/>'
    letters = "KARACHI"
    sign = ""
    for i, ch in enumerate(letters):
        x = 330 + i * 46
        tilt = rnd.uniform(-5, 5)
        sign += (f'<g transform="translate({x} 392) rotate({tilt:.1f})"><g class="pop" style="animation-delay:{1.2 + i*.12:.2f}s">'
                 f'<text y="0" font-family="{DISPLAY}" font-size="44" font-weight="900" fill="{CREAM}" text-anchor="middle">{ch}</text>'
                 f'<rect x="-3" y="2" width="2" height="16" fill="{CREAM}" opacity=".6"/></g></g>')
    windows = "".join(
        f'<rect x="{930 + c*34}" y="{352 + r*22}" width="24" height="12" rx="2" fill="#2b2550">'
        f'<animate attributeName="fill" values="#2b2550;#2b2550;{MUSTARD};{MUSTARD};#2b2550" keyTimes="0;.32;.4;.68;1" '
        f'begin="{(c+r)*.25}s" dur="18s" repeatCount="indefinite"/></rect>'
        for c in range(5) for r in range(2))
    lines = ["Founder of YEEZUS. FinTech @ FAST-NUCES.",
             "Ships AI copilots, payment tools and live event tech.",
             "Built for real crowds, not just demos."]
    tagline = "".join(
        f'<text x="600" y="226" text-anchor="middle" font-family="{BODY}" font-size="24" font-weight="700" fill="{CREAM}" opacity="0">{esc(t)}'
        f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.05;.28;.33;1" begin="{2.2 + i*5}s" dur="15s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" values="0 14;0 0;0 0;0 -10;0 -10" keyTimes="0;.05;.28;.33;1" begin="{2.2 + i*5}s" dur="15s" repeatCount="indefinite"/></text>'
        for i, t in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Asharib Khan">
<style>
.sway{{transform-origin:0 0;animation:sway 5s ease-in-out infinite alternate}}
@keyframes sway{{from{{transform:rotate(-2.5deg)}}to{{transform:rotate(2.5deg)}}}}
.pop{{opacity:0;animation:pop .7s cubic-bezier(.3,1.6,.5,1) forwards}}
@keyframes pop{{from{{opacity:0;transform:translateY(40px) scale(.6)}}to{{opacity:1;transform:none}}}}
.name{{opacity:0;animation:drop 1s .2s cubic-bezier(.2,1.4,.4,1) forwards}}
@keyframes drop{{from{{opacity:0;transform:translateY(-60px)}}to{{opacity:1;transform:none}}}}
.bob{{animation:bob 4s 1.2s ease-in-out infinite}}
@keyframes bob{{50%{{transform:translateY(-6px)}}}}
.drift{{animation:drift 60s linear infinite}}
@keyframes drift{{to{{transform:translateX(-1200px)}}}}
.season{{opacity:0;animation:fade .8s 1s forwards}}
@keyframes fade{{to{{opacity:1}}}}
</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{PLUM}">{sky(f"{PLUM};{INDIGO};{NAVY};{NAVY};{INDIGO};{PLUM};{PLUM}")}</stop>
<stop offset=".55" stop-color="{MAGENTA}">{sky(f"{MAGENTA};{PLUM};{INDIGO};{INDIGO};{PLUM};{MAGENTA};{MAGENTA}")}</stop>
<stop offset="1" stop-color="{ORANGE}">{sky(f"{ORANGE};{MAGENTA};{PLUM};{PLUM};{MAGENTA};{ORANGE};{ORANGE}")}</stop>
</linearGradient>
<radialGradient id="sunglow"><stop offset="0" stop-color="{MUSTARD}" stop-opacity=".7"/><stop offset="1" stop-color="{MUSTARD}" stop-opacity="0"/></radialGradient>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars}
<g><circle cx="980" cy="270" r="150" fill="url(#sunglow)"/><circle cx="980" cy="270" r="62" fill="{MUSTARD}"/>
<animateTransform attributeName="transform" type="translate" values="0 0;0 230;0 230;0 0" keyTimes="0;.35;.65;1" dur="18s" repeatCount="indefinite"/></g>
<g opacity="0"><circle cx="200" cy="110" r="34" fill="{CREAM}"/><circle cx="214" cy="100" r="30" fill="{INDIGO}"/>
<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.33;.42;.6;.68;1" dur="18s" repeatCount="indefinite"/></g>
<g class="drift" opacity=".55" fill="{CREAM}">
<g id="clouds"><ellipse cx="150" cy="150" rx="70" ry="14"/><ellipse cx="520" cy="95" rx="90" ry="12"/><ellipse cx="900" cy="140" rx="60" ry="10"/></g>
<use href="#clouds" x="1200"/></g>
<path d="M0 420 C 200 330 420 340 620 390 S 1000 330 1200 380 V560 H0z" fill="{PLUM}" opacity=".85"/>
{sign}
<path d="M0 470 C 250 410 520 430 760 460 S 1080 410 1200 440 V560 H0z" fill="{INDIGO}"/>
<g><rect x="900" y="338" width="210" height="62" rx="4" fill="{NAVY}"/><rect x="880" y="330" width="250" height="10" rx="3" fill="{NAVY}"/>
<rect x="960" y="400" width="12" height="70" fill="{NAVY}"/><rect x="1060" y="400" width="12" height="70" fill="{NAVY}"/>{windows}
<rect x="1000" y="414" width="110" height="10" rx="5" fill="{TEAL}" opacity=".85"><animate attributeName="opacity" values=".5;.95;.5" dur="3s" repeatCount="indefinite"/></rect></g>
<path d="M0 510 C 300 480 700 500 1200 490 V560 H0z" fill="{NAVY}"/>
{palm(70, 540, 1.15, 0)}{palm(150, 548, .85, .8)}{palm(1150, 540, 1.0, .4)}
<g class="season"><rect x="40" y="34" width="190" height="34" rx="17" fill="{NAVY}" opacity=".55"/>
<circle cx="62" cy="51" r="6" fill="{CORAL}"><animate attributeName="opacity" values="1;.2;1" dur="1.4s" repeatCount="indefinite"/></circle>
<text x="78" y="57" font-family="{MONO}" font-size="15" font-weight="700" fill="{CREAM}" letter-spacing="2">ON AIR · S2026</text></g>
<g class="name"><g class="bob">
<text x="606" y="176" text-anchor="middle" font-family="{DISPLAY}" font-size="104" font-weight="900" fill="{NAVY}" letter-spacing="-2">ASHARIB KHAN</text>
<text x="600" y="170" text-anchor="middle" font-family="{DISPLAY}" font-size="104" font-weight="900" fill="{CREAM}" letter-spacing="-2">ASHARIB KHAN</text>
</g></g>
{tagline}
</g>
</svg>'''
    save("header.svg", svg)


# ---------------------------------------------------------------- section titles
def section(slug, title, sub, accent):
    W, H = 1200, 120
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}">
<style>
.t{{opacity:0;animation:in .8s cubic-bezier(.2,1.3,.4,1) forwards}}
@keyframes in{{from{{opacity:0;transform:translateX(-50px)}}to{{opacity:1;transform:none}}}}
.s{{opacity:0;animation:fade .8s .5s forwards}}@keyframes fade{{to{{opacity:1}}}}
.w{{stroke-dasharray:900;stroke-dashoffset:900;animation:draw 1.6s .3s ease-out forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.tv{{transform-origin:1130px 60px;animation:wob 3s ease-in-out infinite}}
@keyframes wob{{50%{{transform:rotate(-6deg)}}}}
</style>
<g class="t">
<text x="14" y="70" font-family="{DISPLAY}" font-size="52" font-weight="900" fill="{NAVY}">{esc(title)}</text>
<text x="10" y="66" font-family="{DISPLAY}" font-size="52" font-weight="900" fill="{accent}">{esc(title)}</text></g>
<path class="w" d="M10 92 q 20 -12 40 0 t 40 0 t 40 0 t 40 0 t 40 0 t 40 0 t 40 0 t 40 0 t 40 0 t 40 0 t 40 0" fill="none" stroke="{accent}" stroke-width="5" stroke-linecap="round"/>
<text class="s" x="480" y="98" font-family="{MONO}" font-size="16" font-weight="700" fill="#8f86b8" letter-spacing="2">{esc(sub)}</text>
<g class="tv"><rect x="1092" y="30" width="76" height="56" rx="12" fill="{PLUM}"/><rect x="1100" y="38" width="60" height="40" rx="7" fill="{accent}">
<animate attributeName="fill" values="{accent};{TEAL};{MUSTARD};{CORAL};{accent}" dur="4s" repeatCount="indefinite"/></rect>
<path d="M1112 30 l-12 -16 M1148 30 l12 -16" stroke="{PLUM}" stroke-width="4" stroke-linecap="round"/></g>
</svg>'''
    save(f"title-{slug}.svg", svg)


# ---------------------------------------------------------------- episode cards
def card(ep, title, lines, award, chips, status, c1, c2):
    W, H = 600, 340
    st = {"PRIVATE": (NAVY, CREAM, "PRIVATE BUILD"), "LIVE": (TEAL, NAVY, "LIVE"), "OPEN": (MUSTARD, NAVY, "OPEN SOURCE")}[status]
    dot = (f'<circle cx="{W-150}" cy="40" r="5" fill="{NAVY}"><animate attributeName="opacity" values="1;.2;1" dur="1.2s" repeatCount="indefinite"/></circle>'
           if status == "LIVE" else "")
    body = "".join(
        f'<text class="r" style="animation-delay:{.45 + i*.1:.2f}s" x="34" y="{170 + i*26}" font-family="{BODY}" font-size="18" fill="{CREAM}">{esc(l)}</text>'
        for i, l in enumerate(lines))
    cx, chip_svg = 34, ""
    for i, ch in enumerate(chips):
        w = int(len(ch) * 8.4 + 24)
        chip_svg += (f'<g class="r" style="animation-delay:{.8 + i*.08:.2f}s"><rect x="{cx}" y="{H-58}" width="{w}" height="28" rx="14" fill="{NAVY}" opacity=".55"/>'
                     f'<text x="{cx + w/2}" y="{H-39}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{CREAM}">{esc(ch)}</text></g>')
        cx += w + 8
    award_svg = (f'<g class="r" style="animation-delay:.35s"><text x="34" y="132" font-family="{MONO}" font-size="14" font-weight="700" fill="{MUSTARD}" letter-spacing="1">★ {esc(award)}</text></g>'
                 if award else "")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}">
<style>
.r{{opacity:0;animation:rise .7s cubic-bezier(.2,1.2,.4,1) forwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(18px)}}to{{opacity:1;transform:none}}}}
.sweep{{animation:sweep 5s ease-in-out infinite}}
@keyframes sweep{{0%{{transform:translateX(-300px) skewX(-20deg)}}60%,100%{{transform:translateX(900px) skewX(-20deg)}}}}
.big{{animation:float 6s ease-in-out infinite}}@keyframes float{{50%{{transform:translateY(-8px)}}}}
.card{{animation:card .8s cubic-bezier(.2,1.2,.4,1) both}}@keyframes card{{from{{transform:scale(.94);opacity:0}}to{{transform:none;opacity:1}}}}
</style>
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}">
<animate attributeName="stop-color" values="{c2};{c1};{c2}" dur="10s" repeatCount="indefinite"/></stop></linearGradient>
<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="{CREAM}" opacity=".12"/></pattern>
<clipPath id="c"><rect width="{W}" height="{H}" rx="24"/></clipPath>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>
<g class="card" style="transform-origin:300px 170px"><g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="url(#g)"/><rect width="{W}" height="{H}" fill="url(#dots)"/>
<text class="big" x="{W-20}" y="{H-30}" text-anchor="end" font-family="{DISPLAY}" font-size="190" font-weight="900" fill="none" stroke="{CREAM}" stroke-opacity=".18" stroke-width="3">{ep:02d}</text>
<rect class="sweep" x="0" y="-40" width="140" height="{H+80}" fill="url(#sh)"/>
<g class="r" style="animation-delay:.1s"><rect x="34" y="24" width="122" height="30" rx="15" fill="{NAVY}" opacity=".6"/>
<text x="95" y="44" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{CREAM}" letter-spacing="2">S26 · E{ep:02d}</text></g>
<g class="r" style="animation-delay:.15s"><rect x="{W-164}" y="24" width="130" height="30" rx="15" fill="{st[0]}"/>{dot}
<text x="{W-99 + (8 if status == "LIVE" else 0)}" y="44" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{st[1]}" letter-spacing="1.5">{st[2]}</text></g>
<g class="r" style="animation-delay:.25s">
<text x="37" y="105" font-family="{DISPLAY}" font-size="38" font-weight="900" fill="{NAVY}" opacity=".55">{esc(title)}</text>
<text x="34" y="102" font-family="{DISPLAY}" font-size="38" font-weight="900" fill="{CREAM}">{esc(title)}</text></g>
{award_svg}{body}{chip_svg}
</g></g>
</svg>'''
    save(f"ep{ep:02d}.svg", svg)


# ---------------------------------------------------------------- stack ticker
def ticker():
    W, H = 1200, 150
    rows = [
        ["TypeScript", "Python", "C#", "C++", "Java", "SQL", "PL/SQL", "Next.js", "React", "Tailwind", "Three.js", "Remotion"],
        ["FastAPI", "Flask", "ASP.NET", "Supabase", "Postgres", "Oracle 19c", "Expo", "Unity", "OpenCV", "Claude API", "Cloudflare", "Vercel"],
    ]
    colors = [CORAL, MUSTARD, TEAL, "#c9a7ff", ORANGE, BLUE]
    def row(items, y, cls, k):
        x, g = 0, ""
        for i, it in enumerate(items):
            w = int(len(it) * 11 + 40)
            col = colors[(i + k) % len(colors)]
            g += (f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="23" fill="{col}"/>'
                  f'<text x="{x + w/2}" y="{y+30}" text-anchor="middle" font-family="{DISPLAY}" font-size="18" font-weight="900" fill="{NAVY}">{esc(it)}</text>')
            x += w + 14
        return f'<g class="{cls}" style="--w:{x}px"><g>{g}</g><g transform="translate({x} 0)">{g}</g><g transform="translate({2*x} 0)">{g}</g></g>', x
    r1, w1 = row(rows[0], 18, "l", 0)
    r2, w2 = row(rows[1], 84, "rr", 3)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tech stack">
<style>
.l{{animation:l 30s linear infinite}}@keyframes l{{to{{transform:translateX(-{w1}px)}}}}
.rr{{animation:r 34s linear infinite}}@keyframes r{{from{{transform:translateX(-{w2}px)}}to{{transform:translateX(0)}}}}
</style>
<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask></defs>
<rect width="{W}" height="{H}" rx="22" fill="{NAVY}"/>
<g mask="url(#m)">{r1}{r2}</g>
</svg>'''
    save("stack.svg", svg)


# ---------------------------------------------------------------- footer / credits
def footer():
    W, H = 1200, 300
    credits = [("CREATED BY", "Asharib Khan"), ("STUDIO", "YEEZUS"), ("FILMED ON LOCATION", "Karachi, Pakistan"),
               ("SCHOOL", "FAST-NUCES · BS FinTech"), ("NOW PLAYING", "AI · FinTech · live event tech"), ("", "They don't build like us.")]
    block = "".join(
        f'<text x="600" y="{i*70}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{MUSTARD}" letter-spacing="3">{esc(a)}</text>'
        f'<text x="600" y="{i*70 + 30}" text-anchor="middle" font-family="{DISPLAY}" font-size="26" font-weight="900" fill="{CREAM}">{esc(b)}</text>'
        for i, (a, b) in enumerate(credits))
    total = len(credits) * 70
    rnd = random.Random(3)
    stars = "".join(
        f'<circle cx="{rnd.randint(0,W)}" cy="{rnd.randint(0,200)}" r="{rnd.choice([1,1.3,1.8])}" fill="{CREAM}">'
        f'<animate attributeName="opacity" values=".2;1;.2" dur="{rnd.uniform(2,5):.1f}s" begin="{rnd.uniform(0,3):.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(50))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Credits: created by Asharib Khan">
<style>
.roll{{animation:roll 18s -5s linear infinite}}
@keyframes roll{{from{{transform:translateY({H}px)}}to{{transform:translateY(-{total}px)}}}}
.sway{{transform-origin:0 0;animation:sway 5s ease-in-out infinite alternate}}
@keyframes sway{{from{{transform:rotate(-2.5deg)}}to{{transform:rotate(2.5deg)}}}}
</style>
<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{PLUM}"/></linearGradient>
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".75" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fd)"/></mask>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="url(#n)"/>{stars}
<circle cx="1010" cy="80" r="30" fill="{CREAM}"/><circle cx="1023" cy="70" r="27" fill="{NAVY}"/>
<g mask="url(#m)"><g class="roll">{block}</g></g>
<path d="M0 260 C 300 230 700 250 1200 240 V300 H0z" fill="{INDIGO}"/>
{palm(90, 300, .9, 0, INDIGO)}{palm(1110, 300, 1.0, .6, INDIGO)}
</g>
</svg>'''
    save("footer.svg", svg)


if __name__ == "__main__":
    header()
    for slug, t, s, a in [("episodes", "Previously on…", "SEASON 2026 · THE EPISODES", CORAL),
                          ("stack", "The Cast", "WHAT EVERY EPISODE IS BUILT WITH", MUSTARD),
                          ("stats", "Ratings", "UPDATED DAILY BY A GITHUB ACTION", TEAL),
                          ("credits", "Credits", "ROLES, AWARDS AND CERTIFICATIONS", "#c9a7ff")]:
        section(slug, t, s, a)
    eps = [
        ("Fiona", ["An AI finance team for small businesses.", "Agents propose, the engine computes,", "a guardian checks, the owner decides."],
         "FINTECHATHON '26 · INTL TRACK (TSINGHUA PBCSF × WEBANK)", ["Python", "Next.js", "Claude"], "OPEN", MAGENTA, PLUM),
        ("BAAZ", ["Pakistan-wide mobility in one app: rides,", "intercity carpools, community logistics and", "a women-only sanctuary mode."],
         "", ["Expo", "Next.js", "Supabase"], "PRIVATE", BLUE, INDIGO),
        ("Battle of the Brands", ["Event site, phone voting and a live admin", "deck for a university branding battle.", "Load-tested so no real vote is dropped."],
         "RAN LIVE AT FAST-NUCES · NOV 2026", ["Next.js", "Postgres", "TypeScript"], "PRIVATE", CORAL, MAGENTA),
        ("Chai Connect", ["Four apps for one ACM-W event: student", "site, auditorium display, photo drop and a", "game desk, plus a phone-radar Hide & Seek."],
         "ACM-W FAST · 26 NOV 2026", ["Next.js", "Supabase", "Turborepo"], "LIVE", TEAL, BLUE),
        ("SOST Smart Corridor", ["Phone-first trade trust from Kashgar over", "Khunjerab to Sost: read the receipt, seal", "the shipment, prove nothing changed."],
         "URDU · ENGLISH · CHINESE · 21 TESTS PASSING", ["TypeScript", "FastAPI", "PWA"], "PRIVATE", PLUM, NAVY),
        ("Phirao", ["A table QR that turns an anonymous diner", "into a known guest, brings them back on", "WhatsApp and proves the returning revenue."],
         "", ["Next.js", "Postgres", "WhatsApp"], "PRIVATE", "#d9622b", PLUM),
        ("NetSleuth", ["A network forensics instrument: live map,", "command palette, and every finding", "explained with a fix you can act on."],
         "", ["Python", "Networking", "Security"], "PRIVATE", INDIGO, "#0b0c1c"),
        ("Type 19c", ["An enterprise natural-language-to-SQL", "copilot on Oracle Database 19c.", "Ask in English, get grounded queries."],
         "", ["Oracle 19c", "PL/SQL", "Python"], "OPEN", "#7a3b8f", INDIGO),
        ("Skill Issue", ["A climbing-game tournament run live at", "ACM DevDay '26: gated codes, timed runs,", "save wipes and a real-time leaderboard."],
         "STAR PERFORMER · ACM DEVDAY '26", ["C#", "Unity", "ASP.NET"], "OPEN", MAGENTA, NAVY),
        ("KYC + AML", ["Identity checks with document scanning and", "face matching, plus an AML engine that", "catches smurfing across time windows."],
         "", ["React", "FastAPI", "OpenCV", "Pandas"], "OPEN", BLUE, PLUM),
        ("Luxe & Loot · Reen", ["Real storefronts for real brands, each", "with a protected admin vault for orders,", "stock and products."],
         "CLIENT WORK UNDER YEEZUS", ["Next.js", "Supabase", "Drizzle"], "LIVE", CORAL, PLUM),
        ("OOP Arcade", ["A one-screen practice arcade for OOP lab", "finals: tasks, hints and solutions without", "scrolling, so focus stays on the code."],
         "", ["HTML", "JavaScript"], "OPEN", TEAL, INDIGO),
    ]
    for i, e in enumerate(eps, 1):
        card(i, *e)
    ticker()
    footer()
