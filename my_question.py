"""Which weapon for the thief? You type: python3 my_question.py

Same hero, same moment, same dice. Only the weapon in his hand is different, and he has no other one.
"""
from box import ME, Game, dice_of, zm
from step8 import at_his_stairs
from world import DEATHS, O

FIGHTS = 10000
WEAPONS = {"sword": "SWORD", "nasty knife": "KNIFE", "axe": "AXE"}


def fight(copy, typed, weapon):
    """One copy of him goes up the stairs. True if he wins."""
    copy.do("up")
    for _ in range(1000):
        if copy.over or copy.g(DEATHS) or not copy.parent(O["THIEF"]):
            break
        if copy.parent(weapon) == ME:
            copy.do(f"attack thief with {typed}")
        else:
            copy.do(f"take {typed}")                # the thief has knocked it out of his hand
    return copy.g(DEATHS) == 0 and not copy.parent(O["THIEF"])


start = at_his_stairs()                             # he really played up to here, with sword and egg
print(f"{FIGHTS:,} fights with each weapon")
for typed, name in WEAPONS.items():
    there = Game().copy_from(start)
    zm.zm_move(there.block, O["SWORD"], 0)          # he puts his own sword away
    zm.zm_move(there.block, O[name], ME)            # and gets this weapon: the one thing that we change
    copy = Game()
    won = sum(fight(copy.copy_from(there, seed=dice_of(number)), typed, O[name]) for number in range(FIGHTS))
    print(f"  {typed:12s} {won:6,} won = {100 * won / FIGHTS:4.1f} in 100")
