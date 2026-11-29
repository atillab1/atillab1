"""Run the LED commands from open issues and redraw the board block in README.md.

Only issues whose whole title is LED<1-4>=<0|1> are touched. Issue bodies are never read.

  board.py render          redraw README.md from board/state.json
  board.py apply           read open issues, update state.json and README.md
  board.py close           answer and close the issues the last apply handled
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "board" / "state.json"
README = ROOT / "README.md"
HANDLED = Path(os.environ.get("RUNNER_TEMP", ROOT / "board")) / "handled.json"

REPO = "atillab1/atillab1"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/assets"
NEW = f"https://github.com/{REPO}/issues/new"
# GPIOD bit of each LED, in the order the tiles are drawn (bit 15 first)
BIT = {2: 15, 4: 14, 3: 13, 1: 12}
COMMAND = re.compile(r"LED([1-4])=([01])", re.ASCII)
LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})", re.ASCII)
BLOCK = re.compile(r"(<!-- board -->\n).*?(<!-- /board -->)", re.DOTALL)
LOG_LINES = 5
MAX_PER_RUN = 50


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def parse(title):
    m = COMMAND.fullmatch(title)
    return (int(m[1]), int(m[2])) if m else None


def execute(state, led, value):
    mask = 1 << BIT[led]
    state["odr"] = state["odr"] | mask if value else state["odr"] & ~mask


def block(state):
    odr = state["odr"]
    tiles = []
    for led, bit in BIT.items():
        on = odr >> bit & 1
        url = f"{NEW}?title=LED{led}%3D{1 - on}&body=Press+Create.+The+board+reads+the+title+as+one+UART+line."
        tiles.append(f'<a href="{url.replace("&", "&amp;")}"><img src="{RAW}/led{led}-{on}.svg" width="14.9%" '
                     f'alt="LED{led} is {"on" if on else "off"}. Send LED{led}={1 - on}"></a>')
    board = f'<img src="{RAW}/board-{odr >> 12}.svg" width="40%" alt="LCD: GPIOD-&gt;ODR = 0x{odr:04X}">'
    log = [f'{e["at"]}  RX  LED{e["led"]}={e["value"]}  {e["by"]}' for e in state["log"]] or ["waiting for the first command"]
    return (f'<p>{board}{"".join(tiles)}</p>\n\n```\n' + "\n".join(log) + "\n```\n")


def render(state):
    text = README.read_text(encoding="utf-8")
    new, n = BLOCK.subn(lambda m: m[1] + block(state) + m[2], text)
    if n != 1:
        sys.exit("README.md needs exactly one board block")
    README.write_text(new, encoding="utf-8", newline="\n")


def select(issues):
    """Valid commands, oldest first."""
    picked = []
    for i in sorted(issues, key=lambda i: i["number"]):
        if "pull_request" in i or (i.get("user") or {}).get("type") != "User":
            continue
        cmd, by = parse(i["title"]), i["user"]["login"]
        if cmd and LOGIN.fullmatch(by):
            picked.append(dict(number=int(i["number"]), led=cmd[0], value=cmd[1], by=by,
                               at=i["created_at"][:16].replace("T", " ")))
    return picked[:MAX_PER_RUN]


def apply_commands(state, issues):
    done = []
    for c in select(issues):
        if c["number"] <= state["last"]:  # ran before, but closing it failed
            done.append(dict(number=c["number"], odr=state["odr"]))
            continue
        state["last"] = c["number"]
        execute(state, c["led"], c["value"])
        state["log"] = ([{k: c[k] for k in ("at", "led", "value", "by")}] + state["log"])[:LOG_LINES]
        done.append(dict(number=c["number"], odr=state["odr"]))
    return done


def main(action):
    if action == "close":
        for d in json.loads(HANDLED.read_text()):
            path = f"repos/{REPO}/issues/{d['number']}"
            gh("api", f"{path}/comments", "-f",
               f"body=`OK  GPIOD->ODR = 0x{d['odr']:04X}`\n\nThe board at https://github.com/atillab1 is updated.")
            gh("api", "-X", "PATCH", path, "-f", "state=closed", "-f", "state_reason=completed")
        return
    state = json.loads(STATE.read_text(encoding="utf-8"))
    if action == "apply":
        issues = json.loads(gh("api", f"repos/{REPO}/issues?state=open&sort=created&direction=asc&per_page=100"))
        HANDLED.write_text(json.dumps(apply_commands(state, issues)))
        STATE.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8", newline="\n")
    elif action != "render":
        sys.exit(__doc__)
    render(state)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
