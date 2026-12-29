"""Is it still Zork? The same dice and the same nonsense in our box and in Frotz, compared letter by letter.

You need Frotz without a window, it's called dfrotz (Mac: brew install frotz. Linux: sudo apt install frotz).
You type:  python3 step2_frotz.py            40 games
           python3 step2_frotz.py 5000       5,000 games, that's 111 million letters
           python3 step2_frotz.py 40 strict  without forgiving the one space that Frotz puts behind ">"
Try this, too: take the line  story[1] |= 0x20;  out of zm.c, build the box again, and compare 1,000 games.
"""
import os
import random
import re
import shutil
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

from box import FROTZ, ZORK, Game
from world import HERE, MOVES, SCORE

DFROTZ = os.environ.get("DFROTZ") or shutil.which("dfrotz") or shutil.which("dfrotz", path="/usr/games")
WAYS = "north south east west ne nw se sw up down in out".split()
THINGS = (
    "lamp sword knife egg nest leaflet mailbox window sack bottle water garlic lunch rope rug trap door case troll axe "
    "thief stiletto bag painting manual bell book candles torch coffin sceptre matchbook guidebook wrench screwdriver "
    "tube bolt button bar mirror basket trident pump trunk bat jade bracelet coal machine switch plastic boat buoy "
    "shovel sand scarab rainbow pot leaves grating keys coins skeleton cyclops chalice canary bauble ghosts skull me "
    "all it everything").split()
ONE = (
    "take drop open close examine read push move turn climb attack kick rub wave eat drink wind light extinguish enter "
    "ring smell inflate deflate board dig burn raise lower count squeeze shake throw kiss wake find").split() + [
    "look under", "look in", "turn on", "turn off", "listen to", "pick up"]
TWO = ["put {} in {}", "attack {} with {}", "give {} to {}", "throw {} at {}", "tie {} to {}", "unlock {} with {}",
       "turn {} with {}", "light {} with {}", "take {} from {}", "open {} with {}"]
ALONE = [
    "look", "inventory", "wait", "score", "diagnose", "pray", "jump", "echo", "odysseus", "hello", "yell", "launch",
    "verbose", "brief", "superbrief", "version", "again", "xyzzy", "swim", "curse", "take all", "drop all",
    "take all except lamp", "north. south", "troll, hello", "wait. wait. look", "", "say hello", "mumble frotz",
    "what is a grue"]
FIGHTS = ["attack troll with sword", "attack thief with knife", "attack troll with axe", "kill cyclops with sword",
          "attack thief with sword", "take sword", "take knife"]
TO_THE_TROLL = ["south", "east", "open window", "west", "take all", "up", "take knife", "take rope", "down", "west",
                "take lamp", "take sword", "move rug", "open trap door", "turn on lamp", "down", "north"]


def nonsense(seed):
    """250 to 700 lines that nobody would type. Most of these heroes start at the troll."""
    r = random.Random(seed)
    lines = list(TO_THE_TROLL) if r.random() < .7 else []
    wanted = r.randrange(250, 700)
    while len(lines) < wanted:
        x = r.random()
        if x < .42:
            lines.append(r.choice(WAYS))
        elif x < .55:
            lines.append(r.choice(FIGHTS))
        elif x < .62:
            lines.append(r.choice(["take ", "drop "]) + r.choice(THINGS))
        elif x < .80:
            lines.append(r.choice(ONE) + " " + r.choice(THINGS))
        elif x < .90:
            lines.append(r.choice(TWO).format(r.choice(THINGS), r.choice(THINGS)))
        else:
            lines.append(r.choice(ALONE))
    return lines


def ours(seed, lines):
    """Everything our box says, and what a status line would show: room, score, moves."""
    g = Game(seed, FROTZ)
    text, status, used = [g.text], [(g.name(g.g(HERE)), g.g(SCORE), g.g(MOVES))], 0
    for line in lines:
        text.append(g.do(line))
        used += 1
        if g.over:
            break
        now = (g.name(g.g(HERE)), g.g(SCORE), g.g(MOVES))
        if now != status[-1]:
            status.append(now)
    return "".join(text), status, used


STATUS = re.compile(r" ?([^\n>]*?) {4,}Score: (-?\d+) +Moves: (\d+) *\n?")


def theirs(seed, lines):
    """The same from Frotz. Newer ones draw their status line into the text, so we take it out and compare it on its own."""
    done = subprocess.run(
        [DFROTZ, "-s", str(seed), "-p", "-m", "-q", "-Z", "0", "-w", "255", "-h", "250", str(ZORK)],
        input="\n".join(lines) + "\n", capture_output=True, text=True, errors="replace", timeout=300)
    status = []
    for m in STATUS.finditer(done.stdout):
        now = (m[1].strip(), int(m[2]), int(m[3]))
        if not status or status[-1] != now:
            status.append(now)
    return STATUS.sub("\n", done.stdout), status


def tidy(text, strict):
    """Line breaks don't count, because Frotz breaks long lines."""
    text = " ".join(text.split())
    if not strict:
        text = re.sub(r"\(occurrence \d+\)", "", text)          # a remark that Frotz makes, not the game
        text = re.sub(r"> ?", "> ", text)                       # the space behind the little arrow
        text = " ".join(text.split())
    return text[:-3].rstrip() if text.endswith("EOT") else text


def compare(job):
    seed, strict = job
    lines = nonsense(seed)
    a, status_a, used = ours(seed, lines)
    b, status_b = theirs(seed, lines[:used])
    a, b = tidy(a, strict), tidy(b, strict)
    if a == b and status_b in ([], status_a):       # older ones, 2.54 for example, draw no status line here
        return used, len(a), None, bool(status_b)
    k = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return used, len(a), (seed, a[max(0, k - 60):k + 40], b[max(0, k - 60):k + 40]), bool(status_b)


if __name__ == "__main__":
    if not DFROTZ:
        sys.exit("There is no dfrotz on this computer. Mac: brew install frotz. Linux: sudo apt install frotz.")
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    strict = "strict" in sys.argv
    with ProcessPoolExecutor() as cores:
        found = list(cores.map(compare, [(100000 + i * 7919, strict) for i in range(games)], chunksize=4))
    different = [f[2] for f in found if f[2]]
    print(f"{games:,} games, {sum(f[0] for f in found):,} moves, {sum(f[1] for f in found):,} letters")
    print(f"different: {len(different):,} of {games:,}")
    print("compared: every word" + (", and room, score and moves after every line" if all(f[3] for f in found) else ""))
    for seed, a, b in different[:3]:
        print(f"\ngame {seed}, the first place where they part:\n  our box: ...{a}\n  Frotz:   ...{b}")
