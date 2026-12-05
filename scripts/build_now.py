"""Builds assets/now.svg: what I'm building right now, from my latest public push. Run by the assets workflow."""
import json, os, random, sys, urllib.request
from datetime import datetime, timezone
from xml.sax.saxutils import escape as esc

sys.path.insert(0, os.path.dirname(__file__))
from _style import *  # noqa: E402,F401

USER = os.environ.get("PROFILE_USER", "Asharib19khan")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
SKIP = {f"{USER}/{USER}"}  # the profile repo's own bot commits aren't news


def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}", headers={
        "Authorization": f"Bearer {TOKEN}", "User-Agent": "profile-now", "Accept": "application/vnd.github+json"})
    return json.load(urllib.request.urlopen(req, timeout=30))


def latest():
    for e in api(f"/users/{USER}/events/public?per_page=50"):
        if e["type"] != "PushEvent" or e["repo"]["name"] in SKIP or not e.get("public"):
            continue
        try:  # belt and braces: the repo itself must be public right now
            if api(f"/repos/{e['repo']['name']}").get("private", True):
                continue
        except Exception:
            continue
        repo = e["repo"]["name"].split("/", 1)[1]
        msg = ""
        commits = e["payload"].get("commits") or []
        if commits:
            msg = commits[-1]["message"]
        else:
            try:
                msg = api(f"/repos/{e['repo']['name']}/commits/{e['payload']['head']}")["commit"]["message"]
            except Exception:
                msg = "new commits"
        when = datetime.fromisoformat(e["created_at"].replace("Z", "+00:00"))
        return repo, msg.splitlines()[0][:72], when
    return None


def ago(t):
    s = int((datetime.now(timezone.utc) - t).total_seconds())
    for unit, n in (("day", 86400), ("hour", 3600), ("minute", 60)):
        if s >= n:
            v = s // n
            return f"{v} {unit}{'s' if v > 1 else ''} ago"
    return "just now"


def main():
    hit = latest()
    repo, msg, when = hit if hit else ("between commits", "Probably sketching the next thing.", datetime.now(timezone.utc))
    W, H = 1200, 190
    r = random.Random(repo)
    bars = ""
    for i in range(18):
        h = r.randint(20, 70)
        bars += (f'<rect x="{60 + i*14}" y="{150 - h}" width="8" height="{h}" rx="2" fill="{PINK if i % 3 else CYAN}" filter="url(#neon)">'
                 f'<animate attributeName="height" values="{h};{r.randint(6,70)};{r.randint(10,70)};{h}" dur="{r.uniform(.8,1.6):.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{150-h};{150-r.randint(6,70)};{150-r.randint(10,70)};{150-h}" dur="{r.uniform(.8,1.6):.2f}s" repeatCount="indefinite"/></rect>')
    stamp = datetime.now(timezone.utc).strftime("%d %b %Y %H:%M UTC").upper()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Now building {esc(repo)}: {esc(msg)}">'
           f'<style>{fonts()}{BASE_CSS}{NEON_CSS}</style><defs>{GRAIN}{NEON}<clipPath id="c"><rect width="{W}" height="{H}" rx="8"/></clipPath></defs>'
           f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{PANEL}"/>'
           f'<radialGradient id="g" cx=".1" cy=".8" r=".6"><stop offset="0" stop-color="{PINK}" stop-opacity=".18"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>'
           f'<rect width="{W}" height="{H}" fill="url(#g)"/>{bars}'
           f'<line x1="330" y1="36" x2="330" y2="{H-36}" stroke="{LINE}"/>'
           f'<g class="on" filter="url(#neon)"><text x="370" y="58" font-family="{MONO}" font-size="12.5" font-weight="500" fill="{AMBER}" letter-spacing="3">● NOW BUILDING</text></g>'
           f'<text class="r" style="animation-delay:.2s" x="368" y="108" font-family="{SANS}" font-size="44" font-weight="900" fill="{BONE}" letter-spacing="-1.2">{esc(repo)}</text>'
           f'<text class="r" style="animation-delay:.35s" x="370" y="146" font-family="{SERIF}" font-size="26" fill="{CYAN}">“{esc(msg)}”</text>'
           f'<text class="f" x="{W-40}" y="58" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="500" fill="{MUTE}" letter-spacing="2">{esc(ago(when).upper())}</text>'
           f'<text class="f" x="{W-40}" y="{H-28}" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="500" fill="{DIM}" letter-spacing="2">PUBLIC REPOS ONLY · CHECKED {stamp}</text>'
           f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".07"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="8" fill="none" stroke="{LINE}"/></g></svg>')
    save("now.svg", svg)


if __name__ == "__main__":
    main()
