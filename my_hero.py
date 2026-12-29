"""Your own hero. GUIDE.md shows how to give him a rule.

You type:  python3 my_hero.py 2000       2,000 games, and how they end
           python3 my_hero.py watch 97   every move of game number 97
"""
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

from box import words
from rules import *


class MyHero(Hero6):
    """He has all six rules. Write your own below this line, four spaces in."""


def ending(number):
    return MyHero(number).run().cause


def watch(number):
    hero = MyHero(number).run()
    for turn in hero.turns[1:]:
        print(f"[{turn['room']}, strength {turn['hp']}] > {turn['cmd']}")
        print("   " + words(turn["text"]))
    print("How it ended:", hero.cause)


def count(games):
    with ProcessPoolExecutor() as cores:
        endings = list(cores.map(ending, range(games), chunksize=10))
    for cause, heroes in Counter(endings).most_common():
        examples = [number for number in range(games) if endings[number] == cause][:3]
        print(f"{heroes:6,}  {cause:48s} for example game", *examples)


if __name__ == "__main__":
    if sys.argv[1:2] == ["watch"]:
        watch(int(sys.argv[2]))
    else:
        count(int(sys.argv[1]) if sys.argv[1:] else 2000)
