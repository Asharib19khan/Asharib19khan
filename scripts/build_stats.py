"""Builds assets/stats.svg from live GitHub data. Run by .github/workflows/assets.yml daily.
Needs GITHUB_TOKEN (or GH_TOKEN) in the environment. Uses only the standard library."""
import json, os, urllib.request
from datetime import datetime, timezone
from xml.sax.saxutils import escape as esc

USER = os.environ.get("PROFILE_USER", "Asharib19khan")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "stats.svg")

NAVY, INDIGO, PLUM, CREAM, MUSTARD = "#12142b", "#262a5c", "#4a2c6d", "#fdf0d5", "#ffd166"
BAR = ["#ff6f61", "#ffd166", "#2ec4b6", "#c9a7ff", "#ff9f43", "#3a6ea5"]
DISPLAY = "'Arial Black','Arial Rounded MT Bold','Trebuchet MS',Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Courier New',monospace"

Q = """query($login:String!){user(login:$login){
  createdAt
  contributionsCollection{contributionCalendar{totalContributions}}
  repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount nodes{
    stargazerCount languages(first:8,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""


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
    since = datetime.fromisoformat(u["createdAt"].replace("Z", "+00:00")).year
    stats = [(str(contrib), "contributions this year"), (str(repos["totalCount"]), "public repositories"),
             (str(since), "on GitHub since")]

    W, H = 1200, 300
    counters = ""
    for i, (v, label) in enumerate(stats):
        x = 60 + i * 190
        counters += (f'<g class="r" style="animation-delay:{.1 + i*.15:.2f}s">'
                     f'<text x="{x}" y="128" font-family="{DISPLAY}" font-size="46" font-weight="900" fill="{BAR[i]}">{esc(v)}</text>'
                     f'<text x="{x}" y="160" font-family="{MONO}" font-size="12" font-weight="700" fill="{CREAM}" opacity=".75" letter-spacing="1">{esc(label.upper())}</text></g>')
    bars, x0, bw = "", 760, 330
    for i, (name, size) in enumerate(top):
        pct = size / total
        y = 62 + i * 36
        w = max(6, bw * pct / (top[0][1] / total))
        bars += (f'<g class="r" style="animation-delay:{.3 + i*.1:.2f}s">'
                 f'<text x="{x0 - 16}" y="{y + 15}" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="700" fill="{CREAM}">{esc(name)}</text>'
                 f'<rect x="{x0}" y="{y}" width="{bw}" height="20" rx="10" fill="{INDIGO}"/>'
                 f'<rect class="bar" style="animation-delay:{.5 + i*.12:.2f}s" x="{x0}" y="{y}" width="{w:.0f}" height="20" rx="10" fill="{BAR[i % len(BAR)]}"/>'
                 f'<text x="{x0 + w + 10:.0f}" y="{y + 15}" font-family="{MONO}" font-size="13" font-weight="700" fill="{CREAM}" opacity=".8">{pct*100:.1f}%</text></g>')
    stamp = datetime.now(timezone.utc).strftime("%d %b %Y")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub stats for {USER}: {contrib} contributions this year">
<style>
.r{{opacity:0;animation:rise .7s cubic-bezier(.2,1.2,.4,1) forwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:none}}}}
.bar{{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:grow 1.2s cubic-bezier(.2,.9,.3,1) forwards}}
@keyframes grow{{to{{transform:scaleX(1)}}}}
</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{PLUM}"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="22" fill="url(#g)"/>
{counters}
<text class="r" x="60" y="230" font-family="{MONO}" font-size="12" fill="{MUSTARD}" letter-spacing="2">MOST USED LANGUAGES →  ·  PRIVATE PROJECTS NOT COUNTED  ·  UPDATED {stamp.upper()}</text>
{bars}
</svg>'''
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print("wrote stats.svg", contrib, repos["totalCount"], top)


if __name__ == "__main__":
    main()
