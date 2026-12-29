"""Names for the numbers inside Zork, and the map. The game itself has no names for them; step3.py shows how one finds out."""
from collections import deque

from box import ME, Game, zm

# The drawers: 240 numbers. What the first three mean is a rule of the machine, all the others we had to find out.
HERE, SCORE, MOVES, LIT, DEATHS = 0, 1, 2, 51, 102
LOW_TIDE, SPIRITS_GONE = 14, 111

# Marks that a thing can carry, and notes on it.
A = dict(LAND=6, HIDDEN=7, SACRED=9, OPEN=11, ON=19)
STRENGTH, SIZE = 7, 15

# Things.
O = dict(
    JADE=10, TORCH=12, MATCH=17, TRIDENT=23, CANDLES=26, AXE=36, ROPE=58, COAL=60, CANARY=80, BELL=83,
    PAINTING=92, COINS=97, EGG=105, BASKET=108, PUMP=109, SCREWDRIVER=114, EMERALD=119, SCARAB=126,
    SHOVEL=132, BAUBLE=133, SKULL=140, LAMP=146, TROLL=150, POT=154, THIEF=164, KNIFE=165, COFFIN=179,
    TIMBERS=181, BUOY=185, DIAMOND=192, BOOK=196, CASE=197, BAR=201, SCEPTRE=204, MACHINE=207,
    BRACELET=214, GARLIC=217, SWORD=227, TRUNK=229, WRENCH=236, TRAPDOOR=240, CHALICE=242, STILETTO=246)

# What he has to type for a thing, where that isn't simply its name from above.
NAMES = dict(MATCH="matchbook", POT="pot of gold", JADE="figurine", KNIFE="nasty knife", BOOK="black book")

TREASURES = ["EGG", "CANARY", "PAINTING", "BAR", "JADE", "BRACELET", "COINS", "TRIDENT", "EMERALD", "COFFIN",
             "SCEPTRE", "TORCH", "TRUNK", "DIAMOND", "SKULL", "POT", "SCARAB", "CHALICE", "BAUBLE"]

# Rooms.
ROOMS = 39                  # the thing that all rooms are in
R = dict(
    TEMPLE=2, ATLANTIS=4, TREE=5, TIMBER=8, DOME=11, ROUND=15, KITCHEN=27, SLIDE=31, CELLAR=33, HADES=38,
    GAS=46, WEST_HOUSE=64, LIVING=75, CYCLOPS_ROOM=78, TREASURE=82, BEHIND=85, MACHINE_ROOM=89, RESERVOIR=95,
    DAM_BASE=111, DAM_LOBBY=120, GALLERY=122, END_RAINBOW=125, TROLL_ROOM=127, ALTAR=129, SANDY_CAVE=155,
    TINY_CAVE=176, DAM=178, RIVER4=182, RES_NORTH=191, LOUD=205, SKELETON_MAZE=218, STUDIO=220, MAINT=224,
    BAT=235, PATH=238, EGYPT=241, SHAFT=245, DRAFTY=249)
MINE = {245, 93, 46, 3, 16, 72, 156, 8, 249, 89, 112, 90, 173}      # the rooms of the coal mine

# The map. Every room has a note for each direction that leads somewhere.
WAYS = {31: "north", 30: "east", 29: "west", 28: "south", 27: "ne", 26: "nw", 25: "se", 24: "sw",
        23: "up", 22: "down", 21: "in", 20: "out", 19: "land"}


def doors_of(g, room):
    """(which way, to which room, what has to be true for it) for every door of a room."""
    found = []
    for note, way in WAYS.items():
        at = zm.zm_propaddr(g.block, room, note)
        if not at:
            continue
        length = (zm.zm_rb(g.block, at - 1) >> 5) + 1
        to, more = zm.zm_rb(g.block, at), zm.zm_rb(g.block, at + 1)
        if length == 1:
            found.append((way, to, None))
        elif length == 4:
            found.append((way, to, ("drawer", more - 16)))
        elif length == 5:
            found.append((way, to, ("door", more)))
    return found


_g = Game(1)
ALL_ROOMS = _g.children(ROOMS)
DOORS = {room: doors_of(_g, room) for room in ALL_ROOMS}


def is_open(g, needs):
    if needs is None:
        return True
    kind, n = needs
    if kind == "door":
        return g.attr(n, A["OPEN"])
    return g.g(n) != 0


def ways_out(g, here, avoid=()):
    """The doors that he can go through right now. Three of them aren't written in the room's notes."""
    found = [(door, room) for door, room, needs in DOORS[here]
             if is_open(g, needs)]
    if here == R["LIVING"] and g.attr(O["TRAPDOOR"], A["OPEN"]):
        found.append(("down", R["CELLAR"]))
    if here == R["ALTAR"] and g.parent(O["COFFIN"]) != ME:
        found.append(("down", R["TINY_CAVE"]))
    if here == R["STUDIO"] and g.parent(O["LAMP"]) == ME and len(g.children(ME)) <= 2:
        found.append(("up", R["KITCHEN"]))              # the chimney, with hardly anything in his hands
    return [(door, room) for door, room in found
            if room in DOORS and room not in avoid]


def path(g, goal, avoid=()):
    """The shortest way from where he is: a list of (door, room). None if there is no way."""
    start = g.g(HERE)
    came_from, queue = {start: None}, deque([start])
    while queue:
        here = queue.popleft()
        if here == goal:
            break
        for door, room in ways_out(g, here, avoid):
            if room not in came_from:
                came_from[room] = (here, door)
                queue.append(room)
    if goal not in came_from:
        return None
    way = []
    while came_from[goal]:
        here, door = came_from[goal]
        way.append((door, goal))
        goal = here
    return way[::-1]


def nearest(g, ok):
    """The nearest room for which ok(room) is true."""
    best = None
    for room in ALL_ROOMS:
        if ok(room):
            way = path(g, room)
            if way is not None and (best is None or len(way) < best[0]):
                best = (len(way), room)
    return best[1] if best else None
