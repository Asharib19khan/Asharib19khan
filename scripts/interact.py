"""Handles README interactions sent as GitHub issues (run by .github/workflows/interact.yml).

  ttt|move|N        play X on cell N (1-9); the bot answers as O
  ttt|new           start a new game
  guestbook|sign    sign the guestbook with the issue body

Issue text is untrusted: it is only ever parsed with strict allow-lists, never executed or
pasted raw into the README. Run with --init to render the board and sections without an issue.
"""
import json, os, random, re, sys, urllib.request
from datetime import datetime, timezone
from urllib.parse import quote
from xml.sax.saxutils import escape as esc

sys.path.insert(0, os.path.dirname(__file__))
from _style import *  # noqa: E402,F401

# Cobalt palette to match the README; soft glow only.
PANEL, LINE, BONE, MUTE, DIM = "#0d1117", "#1e293b", "#e2e8f0", "#64748b", "#334155"
PINK, CYAN, VIOLET, AMBER = "#3b82f6", "#93c5fd", "#1e3a8a", "#60a5fa"
NEON = NEON.replace('stdDeviation="9"', 'stdDeviation="4"')

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATA = os.path.join(ROOT, "data")
README = os.path.join(ROOT, "README.md")
REPO = os.environ.get("GITHUB_REPOSITORY", "Asharib19khan/Asharib19khan")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
LOGIN_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")


def load(name, default):
    p = os.path.join(DATA, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def dump(name, obj):
    os.makedirs(DATA, exist_ok=True)
    json.dump(obj, open(os.path.join(DATA, name), "w", encoding="utf-8"), indent=1)


def new_game():
    return {"board": [""] * 9, "status": "playing", "moves": 0, "last": None, "winline": None}


def winner(b):
    for l in LINES:
        if b[l[0]] and b[l[0]] == b[l[1]] == b[l[2]]:
            return b[l[0]], l
    return (None, None) if "" in b else ("draw", None)


def bot_move(b):
    free = [i for i in range(9) if not b[i]]
    if random.random() < .2:            # beatable on purpose
        return random.choice(free)
    for mark in ("O", "X"):             # win, else block
        for i in free:
            t = b[:]; t[i] = mark
            if winner(t)[0] == mark:
                return i
    for i in (4, 0, 2, 6, 8, 1, 3, 5, 7):
        if i in free:
            return i


def issue_link(title, body):
    return f"https://github.com/{REPO}/issues/new?title={quote(title)}&body={quote(body)}"


# ------------------------------------------------------------------ board image
def render_board(g, stats):
    W, H = 1200, 520
    cx0, cy0, cs = 300, 50, 135
    grid = ""
    for k in (1, 2):
        grid += f'<line class="draw" x1="{cx0 + k*cs}" y1="{cy0}" x2="{cx0 + k*cs}" y2="{cy0 + 3*cs}" stroke="{VIOLET}" stroke-width="4" filter="url(#neon)"/>'
        grid += f'<line class="draw" x1="{cx0}" y1="{cy0 + k*cs}" x2="{cx0 + 3*cs}" y2="{cy0 + k*cs}" stroke="{VIOLET}" stroke-width="4" filter="url(#neon)"/>'
    marks = ""
    for i, v in enumerate(g["board"]):
        x, y = cx0 + (i % 3) * cs + cs / 2, cy0 + (i // 3) * cs + cs / 2
        last = g["last"] is not None and i in g["last"]
        cls = "on" if last else ""
        if v == "X":
            marks += (f'<g class="{cls}" filter="url(#neon)"><path d="M{x-38} {y-38} L{x+38} {y+38} M{x+38} {y-38} L{x-38} {y+38}" stroke="{PINK}" stroke-width="10" stroke-linecap="round"/></g>')
        elif v == "O":
            marks += f'<g class="{cls}" filter="url(#neon)"><circle cx="{x}" cy="{y}" r="40" fill="none" stroke="{CYAN}" stroke-width="10"/></g>'
        else:
            marks += f'<text x="{x}" y="{y + 12}" text-anchor="middle" font-family="{MONO}" font-size="30" font-weight="500" fill="{DIM}">{i + 1}</text>'
    if g["winline"]:
        a, c = g["winline"][0], g["winline"][2]
        ax, ay = cx0 + (a % 3) * cs + cs / 2, cy0 + (a // 3) * cs + cs / 2
        bx, by = cx0 + (c % 3) * cs + cs / 2, cy0 + (c // 3) * cs + cs / 2
        marks += f'<line class="draw" x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="{AMBER}" stroke-width="8" stroke-linecap="round" filter="url(#neon)"/>'
    msg = {"playing": "YOUR MOVE, X", "X": "YOU BEAT THE BOT", "O": "THE BOT WINS THIS ONE", "draw": "DRAW. RUN IT BACK?"}[g["status"]]
    side = [("GAMES", stats["games"]), ("HUMANS WON", stats["X"]), ("BOT WON", stats["O"]), ("DRAWS", stats["draw"])]
    stat_svg = "".join(
        f'<text x="60" y="{120 + i*78}" font-family="{SANS}" font-size="46" font-weight="900" fill="{BONE}">{v}</text>'
        f'<text x="60" y="{146 + i*78}" font-family="{MONO}" font-size="12" font-weight="500" fill="{MUTE}" letter-spacing="2.5">{k}</text>'
        for i, (k, v) in enumerate(side))
    who = g.get("by")
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Tic-tac-toe board: {msg.lower()}">'
           f'<style>{fonts()}{BASE_CSS}{NEON_CSS}</style><defs>{GRAIN}{NEON.replace('id="neon" x="-20%" y="-60%" width="140%" height="220%"', 'id="neon" filterUnits="userSpaceOnUse" x="0" y="0" width="1200" height="520"')}<clipPath id="c"><rect width="{W}" height="{H}" rx="8"/></clipPath></defs>'
           f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{PANEL}"/>'
           f'<radialGradient id="g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".35"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>'
           f'<rect width="{W}" height="{H}" fill="url(#g)"/>{grid}{marks}{stat_svg}'
           f'<g class="on" filter="url(#neon)"><text x="{W-60}" y="120" text-anchor="end" font-family="{SERIF}" font-size="44" fill="{PINK if g["status"] in ("playing", "X") else CYAN}">{msg.title()}</text></g>'
           f'<text x="{W-60}" y="160" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="500" fill="{MUTE}" letter-spacing="2.5">MOVE {g["moves"]}{" · LAST: @" + esc(who.upper()) if who else ""}</text>'
           f'<text x="{W-60}" y="{H-26}" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="500" fill="{DIM}" letter-spacing="2.5">PICK A CELL BELOW · A GITHUB ACTION PLAYS IT</text>'
           f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".07"/><rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="8" fill="none" stroke="{LINE}"/></g></svg>')
    save("board.svg", svg)


# ------------------------------------------------------------------ README sections
def replace_section(text, tag, body):
    a, b = f"<!--{tag}:START-->", f"<!--{tag}:END-->"
    i, j = text.index(a) + len(a), text.index(b)
    return text[:i] + "\n" + body + "\n" + text[j:]


def game_md(g):
    v = f"{g['moves']}-{g.get('id', 0)}"
    img = f'<img src="https://raw.githubusercontent.com/{REPO}/main/assets/board.svg?v={v}" width="100%" alt="Tic-tac-toe board">'
    if g["status"] == "playing":
        rows = []
        for r in range(3):
            cells = []
            for c in range(3):
                i = r * 3 + c
                v_ = g["board"][i]
                if v_:
                    cells.append(f'<td align="center" width="64" height="48"><b>{"✕" if v_ == "X" else "◯"}</b></td>')
                else:
                    href = issue_link(f"ttt|move|{i + 1}", "Just press Submit new issue. A GitHub Action will play your move and the bot will answer within a minute.")
                    cells.append(f'<td align="center" width="64" height="48"><a href="{href}"><b>{i + 1}</b></a></td>')
            rows.append("<tr>" + "".join(cells) + "</tr>")
        moves = '<table align="center">' + "".join(rows) + "</table>"
        hint = "<p align=\"center\"><sub>Click a number, then press <b>Submit new issue</b>. Your X lands and my bot answers in about a minute.</sub></p>"
    else:
        moves = ""
        hint = f'<p align="center"><a href="{issue_link("ttt|new", "Just press Submit new issue to start a fresh game.")}"><b>Start a new game ↗</b></a></p>'
    return f"{img}\n{moves}\n{hint}"


def clean_msg(s):
    s = re.sub(r"\s+", " ", s or "").strip()
    s = re.sub(r"[^A-Za-z0-9 .,!?'’\-:;]", "", s)
    return s[:110].strip()


def guest_md(book):
    if not book:
        body = "<sub>No signatures yet. Be the first.</sub>"
    else:
        body = "\n".join(f"> **“{e['msg']}”**  \n> <sub>[{e['login']}](https://github.com/{e['login']}) · {e['date']}</sub>\n" for e in book[:6])
    link = issue_link("guestbook|sign", "Replace this line with your message (letters and basic punctuation, up to 110 characters).")
    return f'{body}\n\n<p align="center"><a href="{link}"><b>Sign the guestbook ↗</b></a></p>'


def write_readme(g, book):
    t = open(README, encoding="utf-8").read()
    t = replace_section(t, "GAME", game_md(g))
    if "<!--GUESTBOOK:START-->" in t:
        t = replace_section(t, "GUESTBOOK", guest_md(book))
    open(README, "w", encoding="utf-8", newline="\n").write(t)


def gh(method, path, payload):
    if not TOKEN:
        return
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}{path}", method=method,
                                 data=json.dumps(payload).encode(),
                                 headers={"Authorization": f"Bearer {TOKEN}", "User-Agent": "profile-interact",
                                          "Accept": "application/vnd.github+json"})
    urllib.request.urlopen(req, timeout=30)


def main():
    g = load("game.json", new_game())
    stats = load("game_stats.json", {"games": 0, "X": 0, "O": 0, "draw": 0})
    book = load("guestbook.json", [])
    reply = None
    if "--init" not in sys.argv:
        ev = json.load(open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8"))
        issue = ev["issue"]
        login = issue["user"]["login"] if LOGIN_RE.match(issue["user"]["login"]) else "someone"
        title = (issue.get("title") or "").strip().lower()
        m = re.fullmatch(r"ttt\|move\|([1-9])", title)
        if m:
            i = int(m.group(1)) - 1
            if g["status"] != "playing":
                reply = "That game is already over. Start a new one from the profile."
            elif g["board"][i]:
                reply = f"Cell {i + 1} is already taken. Pick another from the profile."
            else:
                g["board"][i] = "X"; g["moves"] += 1; g["by"] = login; g["last"] = [i]
                w, line = winner(g["board"])
                if not w:
                    j = bot_move(g["board"]); g["board"][j] = "O"; g["moves"] += 1; g["last"] = [i, j]
                    w, line = winner(g["board"])
                if w:
                    g["status"], g["winline"] = w, line
                    stats["games"] += 1; stats[w] += 1
                reply = {"playing": f"X on {i + 1}. The bot answered. Your move again on the profile.",
                         "X": "You won. The bot is reconsidering its life choices.",
                         "O": "The bot took this one. Rematch from the profile.",
                         "draw": "Draw. Start a new game from the profile."}[g["status"]]
        elif title == "ttt|new":
            if g["status"] == "playing" and g["moves"]:
                reply = "A game is still running. Finish it first."
            else:
                gid = g.get("id", 0) + 1
                g = new_game(); g["id"] = gid; g["by"] = login
                reply = "New game is up. You're X."
        elif title == "guestbook|sign":
            msg = clean_msg(issue.get("body"))
            if len(msg) < 2 or msg.lower().startswith("replace this line"):
                reply = "I couldn't read a message there. Try again with a short note."
            else:
                book.insert(0, {"login": login, "msg": msg, "date": datetime.now(timezone.utc).strftime("%d %b %Y")})
                book = book[:30]
                reply = "Signed. Thanks for stopping by."
        else:
            return
        gh("POST", f"/issues/{issue['number']}/comments", {"body": f"{reply}\n\n[Back to the profile](https://github.com/{REPO.split('/')[0]})"})
        gh("PATCH", f"/issues/{issue['number']}", {"state": "closed"})
    dump("game.json", g); dump("game_stats.json", stats); dump("guestbook.json", book)
    render_board(g, stats)
    write_readme(g, book)


if __name__ == "__main__":
    main()
