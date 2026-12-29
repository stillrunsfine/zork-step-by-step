"""Step 4. The map, and the way through it. You type: python3 step4.py"""
from box import Game
from world import A, ALL_ROOMS, DOORS, HERE, R, nearest, path, ways_out


def pour(g):
    """Pour water on the map where he stands. After each step: which rooms are newly wet?"""
    wet, edge = {g.g(HERE)}, [g.g(HERE)]
    while edge:
        yield edge
        edge = [room for here in edge for _, room in ways_out(g, here)]
        edge = [room for room in dict.fromkeys(edge) if room not in wet]
        wet.update(edge)


def show_water(g):
    rooms = 0
    for step, edge in enumerate(pour(g)):
        rooms += len(edge)
        names = ", ".join(dict.fromkeys(g.name(room) for room in edge))
        print(f"  step {step}: {names}" if len(names) < 95 else f"  step {step}: {len(edge)} rooms")
    print(f"  wet: {rooms} rooms")


def show_way(g, name):
    way = path(g, R[name])
    if way is None:
        print(f"  {g.name(g.g(HERE))} to {g.name(R[name])}: no way")
    else:
        print(f"  {g.name(g.g(HERE))} to {g.name(R[name])}:", ", ".join(door for door, room in way))


g = Game(seed=1)
print(f"{len(ALL_ROOMS)} rooms. The first one has these doors:")
for door, room, needs in DOORS[g.g(HERE)]:
    print(f"  {door:5s} {g.name(room)}" + ("" if needs is None else "   (only when something is true)"))

print("\nWater, poured in front of the house:")
show_water(g)
show_way(g, "TREE")
show_way(g, "KITCHEN")

print("\nHe walks round the house and opens the window. Water again:")
for line in ("south", "east", "open window"):
    g.do(line)
show_water(g)
show_way(g, "LIVING")

print("\nAnd in the living room there's a trap door under the rug:")
for line in ("west", "west", "take lamp", "move rug"):
    g.do(line)
show_way(g, "CELLAR")
g.do("open trap door")
print("  open trap door")
show_way(g, "CELLAR")
show_way(g, "GALLERY")

g.do("turn on lamp")
g.do("down")
room = nearest(g, lambda room: g.attr(room, A["ON"]))
print(f"\nHe's in the {g.name(g.g(HERE))}. The nearest room with a light of its own: {g.name(room)}")
