"""Step 6. Teach him not to die. The rules are in rules.py, one after the other.

You type:  python3 step6.py            game 1,227 without any of the six rules: he dies
           python3 step6.py 1          the same game, with the first rule. Then 2, 3, 4, 5, and 6
           python3 step6.py all        all seven, one line each
           python3 step6.py 3 whole    every move of the game with three rules
           python3 step6.py 3 game 42  another game
           python3 step6.py bat game 0 the hero of step 7 who forgets the garlic
"""
import sys

import rules
from box import words

HEROES = {str(n): hero for n, hero in enumerate(rules.HEROES)}
HEROES.update(bat=rules.Forgetful, garlic=rules.Remembers)
WHO = sys.argv[1] if sys.argv[1:] else "0"
if WHO not in HEROES and WHO != "all":
    sys.exit("After step6.py comes a number from 0 to 6, or one of these words: all, bat, garlic")
if sys.argv[2:3] == ["game"] and not (sys.argv[3:] and sys.argv[3].isdigit()):
    sys.exit("After the word game comes a number, for example: game 42")
if sys.argv[2:3] and sys.argv[2] not in ("game", "whole"):
    sys.exit("The second word can be: whole, or game and a number, for example: game 42")
NUMBER = int(sys.argv[3]) if sys.argv[2:3] == ["game"] else 1227


def play(number):
    return HEROES[WHO](number).run()


def last_three():
    hero = play(1227)
    for turn in hero.turns[-3:]:
        print(">", turn["cmd"], turn["text"])
    return hero


def whole(hero):
    for turn in hero.turns[1:]:
        dark = "" if turn["light"] else ", dark"
        print(f"[{turn['room']}, strength {turn['hp']}, {turn['score']} points{dark}]")
        print(">", turn["cmd"])
        print("   " + words(turn["text"]))
    return hero


if __name__ == "__main__":
    if WHO == "all":
        print(f"Game {NUMBER:,}")
        for n in range(7):
            hero = rules.play(NUMBER, n)
            print(f"  rules: {n}   {hero.cause}   ({hero.turns[-1]['score']} points)")
    else:
        hero = last_three() if len(sys.argv) < 3 else whole(play(NUMBER))
        who = f"rules: {WHO} of 6" if WHO.isdigit() else f"hero: {WHO}"
        print(f"\nGame {NUMBER:,}, {who}. How it ended: {hero.cause}")
