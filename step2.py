"""Step 2. The box works: the first conversation, and the first hero.

You type:  python3 step2.py           he says 500 things without looking. At the end, you see his number
           python3 step2.py hero 4711 the hero with that number, once more
           python3 step2.py 10000     10,000 heroes like him, and how well they do
"""
import random
import sys
from concurrent.futures import ProcessPoolExecutor

from box import PYTHON, Game, dice_of
from world import DEATHS, O, SCORE, TREASURES

LINES = ["north", "south", "east", "west", "up", "down",
         "open mailbox", "open window", "read leaflet", "eat leaflet",
         "take lamp", "take egg", "eat house", "climb tree",
         "attack troll with sword", "attack house with leaflet",
         "pray", "jump", "wait", "enter house"]


def first_conversation():
    g = Game(seed=1)
    print(g.text + "open mailbox")
    print(g.do("open mailbox"))


def first_hero(number):
    random.seed(number)                 # the same number is the same hero
    g = Game(seed=1)
    for move in range(500):
        line = random.choice(LINES)
        print(">", line, g.do(line))
    best = one_like_him(number, dice=1)[0]
    print(f"\nThis was hero number {number:,}. At his best, he had {best} of 350 points.")
    print(f"To see him again, type: {PYTHON} step2.py hero {number}")


def one_like_him(number, dice=None):
    """How well does he do? (his best score, treasures in the glass case, did he die?)"""
    chance = random.Random(number)
    g = Game(dice or dice_of(number))
    best = 0
    for move in range(500):
        g.do(chance.choice(LINES))
        best = max(best, g.g(SCORE))
        if g.over:
            break
    return best, sum(g.parent(O[t]) == O["CASE"] for t in TREASURES), g.g(DEATHS) > 0


def many_like_him(heroes):
    with ProcessPoolExecutor() as cores:
        games = list(cores.map(one_like_him, range(heroes), chunksize=20))
    best = max(game[0] for game in games)
    print(f"{heroes:,} heroes, 500 moves each")
    print(f"best score: {best} of 350, reached by {sum(game[0] == best for game in games):,} of them")
    print(f"treasures in the glass case, all together: {sum(game[1] for game in games)}")
    print(f"heroes who died at least once: {sum(game[2] for game in games):,}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["hero"]:
        first_hero(int(sys.argv[2]))
    elif len(sys.argv) > 1:
        many_like_him(int(sys.argv[1]))
    else:
        first_conversation()
        first_hero(random.randrange(1, 100000))
