"""Step 7. Dice, copies, and many games.

You type:  python3 step7.py            the same number is the same game, and one moment copied 10,000 times
           python3 step7.py 2000       2,000 games, and how they end (about 20 seconds)
           python3 step7.py 60000      60,000 games on all your cores (a minute or two)
           python3 step7.py 2000 3     the same with only the first three rules: 0 to 6
           python3 step7.py 2000 bat   the hero who forgets the garlic. Which line does he need?
"""
import sys
import time
from collections import Counter, namedtuple
from concurrent.futures import ProcessPoolExecutor

import rules
from box import Game, dice_of, words, zm
from world import DEATHS

End = namedtuple("End", "number cause score lines")
WHICH = sys.argv[2] if len(sys.argv) > 2 else "6"
HERO = {"bat": rules.Forgetful, "garlic": rules.Remembers}.get(WHICH) or rules.HEROES[int(WHICH)]


def play(number):
    """One whole game, and only what's worth keeping: which one, how it ended, how far he got."""
    hero = HERO(number).run()
    return End(number, hero.cause, hero.turns[-1]["score"], len(hero.turns) - 1)


def same_number():
    print("Two games with the number 7. The same words?")
    a, b = Game(seed=7), Game(seed=7)
    for line in ["jump", "jump", "jump", "jump"]:
        print(a.do(line) == b.do(line))


def one_moment():
    """Game 1,227 with three rules, just after the thief has taken the torch. Copy him, and swap only the dice in each copy."""
    hero = rules.play(1227, rules=3)
    dark = next(i for i, turn in enumerate(hero.turns) if not turn["light"])
    there = Game(dice_of(1227))
    for turn in hero.turns[1:dark + 1]:
        there.do(turn["cmd"])
    print(f"\nHis whole game is one block of memory: {zm.zm_size():,} bytes.")
    print("He's in the mine, and the game has just said:", words(there.text).split('" ')[-1])
    copy, copies = Game(), 10000
    for line in ("north", "wait"):
        eaten = 0
        for number in range(copies):
            copy.copy_from(there, seed=dice_of(number))
            copy.do(line)
            eaten += copy.g(DEATHS)
        print(f"  {copies:,} copies type {line}: {eaten:,} of them are eaten")


def two_thousand():
    ends = Counter()
    for number in range(2000):
        ends[play(number).cause] += 1
    print(ends.most_common(7))


def sixty_thousand():
    with ProcessPoolExecutor(12) as cores:
        games = list(cores.map(play, range(60000)))
    return games


def any_number(n):
    with ProcessPoolExecutor() as cores:
        return list(cores.map(play, range(n), chunksize=10))


def report(games, seconds):
    """The piles, the biggest one first, with a few numbers from each: type one of them into step6.py."""
    piles = {}
    for game in games:
        piles.setdefault(game.cause, []).append(game.number)
    print(f"{len(games):,} whole games in {seconds:.1f} seconds, {len(games) / seconds:,.0f} a second")
    for cause, numbers in sorted(piles.items(), key=lambda pile: -len(pile[1])):
        print(f"  {len(numbers):6,}  {cause:55s} for example game {', '.join(map(str, numbers[:3]))}")


if __name__ == "__main__":
    start = time.time()
    if len(sys.argv) < 2:
        same_number()
        one_moment()
    elif sys.argv[1] == "2000" and WHICH == "6":
        two_thousand()
        print(f"({time.time() - start:.0f} seconds, one game after the other)\n")
        start = time.time()
        report(any_number(2000), time.time() - start)
    elif sys.argv[1] == "60000":
        games = sixty_thousand()
        report(games, time.time() - start)
    else:
        games = any_number(int(sys.argv[1]))
        report(games, time.time() - start)
