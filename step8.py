"""Step 8. One line of Zork changed. You type: python3 step8.py

The hero gives the thief a present, an egg full of jewels, and then he attacks him with his sword.
Once in Zork as it is, and once in Zork with one line taken out. Same hero, same dice.

The line, in Zork's own code (1actions.zil, lines 3820 and 3821):

    (<AND <EQUAL? .O ,THIEF> ,THIEF-ENGROSSED>
     <SETG THIEF-ENGROSSED <>>)

In the file, the second one is three bytes: put into a drawer, drawer 22, a zero.
(0D is the order. 26 is the drawer: the file counts from 16, and 16 + 22 is 26 in hex.)
Found by squam in the forum intfiction.org, 14 November 2025.
"""
import json
import os
import subprocess
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
AT = 67455
FIGHTS = 60000


def take_the_line_out():
    from box import PYTHON, ZORK                        # this also checks that it's the right Zork
    game = bytearray(ZORK.read_bytes())
    if game[AT:AT + 3] != bytes.fromhex("0D 26 00"):
        raise SystemExit(f"The line isn't where it should be. Type: {PYTHON} get_zork.py")
    game[AT:AT + 3] = bytes.fromhex("B4 B4 B4")
    new = FOLDER / "zork1-changed.new"
    new.write_bytes(game)
    os.replace(new, FOLDER / "zork1-changed.z3")        # all of it, or nothing


def at_his_stairs():
    """A hero who really played up to here: the egg and the sword in his hands, not hurt, 50 points."""
    from rules import O, R, SCORE, Dead, Hero6, Lost, Stuck
    for number in range(1000):
        hero = Hero6(number)
        try:
            hero.leg_surface()
            hero.drop("KNIFE")
            for line in ("move rug", "open trap door", "turn on lamp", "down"):
                hero.do(line)
            hero.battle("troll")
            hero.goto(R["SKELETON_MAZE"])
            hero.take("COINS")
            hero.goto(R["CYCLOPS_ROOM"])
            hero.do("ulysses")
        except (Dead, Lost, Stuck):
            continue
        if (hero.inhand("EGG") and hero.inhand("SWORD") and hero.wound() == 0
                and hero.strength_of("thief") == 5 and hero.g.g(SCORE) == 50):
            return hero.g
    raise SystemExit("no clean game found")


def fight(number, present):
    """One copy of him goes up the stairs. True if he wins."""
    from box import ME, dice_of
    from world import DEATHS, O
    g = GAME.copy_from(START, seed=dice_of(number))
    g.do("up")
    if present:
        g.do("give egg to thief")
    for _ in range(10000):                              # no fight takes that long, but this way each one ends
        if g.over or g.g(DEATHS) or not g.parent(O["THIEF"]):
            break
        if g.parent(O["SWORD"]) == ME:
            g.do("attack thief with sword")
        else:
            g.do("take sword")
    return g.g(DEATHS) == 0 and not g.parent(O["THIEF"])


def many_fights(job):
    global GAME, START
    first, last, present = job
    if "START" not in globals():
        from box import Game
        START, GAME = at_his_stairs(), Game()
    return sum(fight(number, present) for number in range(first, last))


def won(fights, present):
    jobs = [(n, min(n + 1000, fights), present) for n in range(0, fights, 1000)]
    with ProcessPoolExecutor() as cores:
        return sum(cores.map(many_fights, jobs))


def in_this_zork(name, fights):
    """The box holds one Zork at a time, so each of the two gets a Python of its own."""
    done = subprocess.run([sys.executable, __file__, "count", str(fights)], cwd=FOLDER,
                          env=dict(os.environ, ZORK=str(FOLDER / name)), capture_output=True, text=True)
    if done.returncode:
        sys.exit(done.stderr)
    return json.loads(done.stdout)


if __name__ == "__main__":
    if sys.argv[1:2] == ["count"]:
        n = int(sys.argv[2])
        print(json.dumps(dict(egg=won(n, True), alone=won(n, False))))
        sys.exit()
    fights = int(sys.argv[1]) if len(sys.argv) > 1 else FIGHTS
    take_the_line_out()
    print("three bytes, at place 67455: 0D 26 00 is now B4 B4 B4 (three times: do nothing)")
    print(f"{fights:,} fights each, sword against the thief:")
    for name in ("zork1.z3", "zork1-changed.z3"):
        r = in_this_zork(name, fights)
        print(f"  {name:17s} with the egg {r['egg']:6,} won = {100 * r['egg'] / fights:4.1f} in 100"
              f"     without a present {r['alone']:6,} won = {100 * r['alone'] / fights:4.1f} in 100")
