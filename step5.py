"""Step 5. The plan: ten trips, and one whole game. You type: python3 step5.py

The plan itself is in hero.py: LEGS, and one function for each trip. This hero knows nothing about danger yet.
"""
import sys

from hero import Hero
from world import O, TREASURES

number = int(sys.argv[1]) if len(sys.argv) > 1 else 0
hero = Hero(number)
hero.run()

print(f"Game number {number}")
trips = []
for turn in hero.turns[1:]:
    if not trips or trips[-1][0] != turn["leg"]:
        trips.append([turn["leg"], 0, 0])
    trips[-1][1] += 1
    trips[-1][2] = turn["score"]
for trip, typed, score in trips:
    print(f"  {trip:9s} {typed:4d} lines typed   {score:3d} points")

home = [o for o in TREASURES if hero.g.parent(O[o]) == O["CASE"]]
print(f"{len(home)} of 19 treasures in the glass case, {hero.turns[-1]['score']} of 350 points, "
      f"{len(hero.turns) - 1} lines typed")
print("How it ended:", hero.result if hero.result == "won" else hero.cause)
