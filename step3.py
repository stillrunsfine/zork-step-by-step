"""Step 3. His eyes: which number in the memory is what? You type: python3 step3.py"""
from box import ME, Game, words
from world import O, SCORE, STRENGTH

g = Game(seed=1)
for line in ("north", "north", "up", "take egg", "down", "south", "east", "open window", "west", "west",
             "take lamp", "move rug", "open trap door", "turn on lamp", "down"):
    g.do(line)


def snap(g):
    """All 240 drawers, written down."""
    return [g.g(n) for n in range(240)]


def show(line):
    """Do one thing, and print which drawers have changed."""
    a = snap(g)
    answer = words(g.do(line))
    b = snap(g)
    print(f"\n> {line}\n  {answer[:75]}")
    print("  " + ",  ".join(f"{n}: {a[n]} to {b[n]}" for n in range(240) if a[n] != b[n]))


print("He's in the cellar, and his lamp is on.\n")
print("Turn off the lamp. These drawers have changed:")
before = snap(g)
g.do("turn off lamp")
after = snap(g)
print([n for n in range(240) if before[n] != after[n]])

print("\nAgain, on and off. Only one drawer goes 1, 0, 1, 0: number 51. That's the light.")
show("turn on lamp")
show("turn off lamp")
show("turn on lamp")

if g.parent(O["LAMP"]) == ME:
    print("I've got the lamp.")
print("The garlic is in:", g.name(g.parent(O["GARLIC"])))
print("What Zork calls you:", g.name(ME))
print("How strong you are:", 2 + g.g(SCORE) // 70 + g.prop(ME, STRENGTH), "(2, and one for every 70 points, and less when you're hurt)")

show("turn off lamp")
print("\nAnd now one step in the dark. Look at 0 (the room), 1 (the score) and 102.")
show("south")

print("\nHe walks home, goes down again without a light, and dies once more. Look at 102.")
for line in ("east", "south", "east", "west", "west", "open trap door", "down"):
    g.do(line)
show("south")
