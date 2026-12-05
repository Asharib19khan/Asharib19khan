"""Builds assets/stats.svg from live GitHub data. Run by .github/workflows/snake.yml every 12 hours.
Needs GITHUB_TOKEN (or GH_TOKEN). Counts public repositories only, so local and CI runs match."""
import json, os, sys, urllib.request
from datetime import datetime, timezone
from xml.sax.saxutils import escape as esc

sys.path.insert(0, os.path.dirname(__file__))
from _style import *  # noqa: E402,F401

USER = os.environ.get("PROFILE_USER", "Asharib19khan")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

Q = """query($login:String!){user(login:$login){
  createdAt
  contributionsCollection{contributionCalendar{totalContributions}}
  repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{
    languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""


def gql():
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": Q, "variables": {"login": USER}}).encode(),
                                 headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-stats"})
    return json.load(urllib.request.urlopen(req, timeout=30))["data"]["user"]


def main():
    u = gql()
    repos = u["repositories"]
    langs = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: -x[1])[:6]
    contrib = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    stats = [(f"{contrib}", "CONTRIBUTIONS", "this year"), (f"{repos['totalCount']}", "PUBLIC REPOS", "plus private builds"),
             ("2", "STAR PERFORMER", "DevDay '26 · PROCOM '26")]

    W, H = 1200, 300
    out = ""
    for i, (v, k, s) in enumerate(stats):
        x, d = 48, .1 + i * .15
        y = 62 + i * 78
        out += (f'<g class="r" style="animation-delay:{d:.2f}s">'
                f'<text x="{x}" y="{y + 38}" font-family="{SANS}" font-size="58" font-weight="900" fill="#ffe0ec" filter="url(#neon)" letter-spacing="-2">{esc(v)}</text>'
                f'<text x="{x + 170}" y="{y + 14}" font-family="{MONO}" font-size="12" font-weight="500" fill="{AMBER}" letter-spacing="2.5">{k}</text>'
                f'<text x="{x + 170}" y="{y + 38}" font-family="{SERIF}" font-size="24" fill="{MUTE}">{esc(s)}</text></g>')
        if i < 2:
            out += f'<line class="draw" style="animation-delay:{d:.2f}s" x1="48" y1="{y + 60}" x2="520" y2="{y + 60}" stroke="{LINE}"/>'
    x0, bw = 760, 330
    out += f'<line class="f" x1="600" y1="40" x2="600" y2="{H - 40}" stroke="{LINE}"/>'
    out += f'<text class="r" x="640" y="50" font-family="{MONO}" font-size="12" font-weight="500" fill="{AMBER}" letter-spacing="2.5">LANGUAGES · PUBLIC CODE</text>'
    shades = [PINK, CYAN, AMBER, "#a98bff", BONE, MUTE]
    for i, (name, size) in enumerate(top):
        pct = size / total
        y = 72 + i * 32
        w = max(4, bw * pct / (top[0][1] / total))
        out += (f'<g class="r" style="animation-delay:{.3 + i*.08:.2f}s">'
                f'<text x="640" y="{y + 12}" font-family="{MONO}" font-size="13" font-weight="500" fill="{BONE}">{esc(name)}</text>'
                f'<rect x="{x0}" y="{y + 3}" width="{bw}" height="10" fill="{LINE}"/>'
                f'<rect class="bar" style="animation-delay:{.5 + i*.1:.2f}s" x="{x0}" y="{y + 3}" width="{w:.0f}" height="10" fill="{shades[i]}"/>'
                f'<text x="{W - 48}" y="{y + 12}" text-anchor="end" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{MUTE}">{pct*100:.1f}%</text></g>')
    stamp = datetime.now(timezone.utc).strftime("%d %b %Y").upper()
    out += f'<text class="f" x="640" y="{H - 22}" font-family="{MONO}" font-size="11" font-weight="500" fill="{DIM}" letter-spacing="2.5">UPDATED {stamp}</text>'
    css = """.bar{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:grow 1.4s cubic-bezier(.16,1,.3,1) forwards}
@keyframes grow{to{transform:scaleX(1)}}"""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{contrib} contributions this year, {repos["totalCount"]} public repositories">'
           f'<style>{fonts()}{BASE_CSS}{NEON_CSS}{css}</style><defs>{GRAIN}{NEON}<clipPath id="c"><rect width="{W}" height="{H}" rx="6"/></clipPath></defs>'
           f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{PANEL}"/>{out}'
           f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="6" fill="none" stroke="{LINE}"/>'
           f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".06"/></g></svg>')
    save("stats.svg", svg)


if __name__ == "__main__":
    main()
