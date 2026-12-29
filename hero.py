"""The hero: eyes, a map and a plan. He knows nothing about danger yet; that's what rules.py is for.

What he may know: the map, the puzzles, how he feels, what he carries, and where his things are.
What he never looks at: the dice, and where the thief is when you couldn't see him either.
"""
from box import Game, dice_of
from world import *


class Dead(Exception):
    """He was killed. Zork would wake him up again, but we count the first death as the end."""


class Stuck(Exception):
    """He's alive, but he can't go on. That's our fault, not Zork's."""


class Lost(Exception):
    """Something he needs is gone for good."""


class Robbed(Exception):
    """The thief took something in the middle of a trip: hunt him first, then finish the trip."""


ENDINGS = [
    ("slithered into the", "eaten by a grue"), ("slavering fangs", "eaten by a grue"),
    ("hole collapses", "buried"), ("BOOOOO", "blown up by gas"), ("waterfalls", "over the waterfall"),
    ("cyclops, tired", "eaten by the cyclops"), ("drown", "drowned")]


def called(o):
    """What he types for a thing."""
    return NAMES.get(o, o.lower())


class Hero:
    garlic_against_the_bat = True
    keeps_fire_from_gas = True

    def __init__(self, number=0, game=None):
        self.g = game or Game(dice_of(number))
        self.turns = []                 # everything he types, and everything he hears
        self.legs_done = []
        self.where = "start"            # which trip he's on
        self.enemy = None
        self.lamp_empty = False
        self.result = self.cause = None
        self.note(None, self.g.text)

    # ---- his hands ---------------------------------------------------------------------------------
    def do(self, line):
        """Type one line. Afterwards: is he still alive, and is there still light?"""
        g, deaths = self.g, self.g.g(DEATHS)
        text = g.do(line)
        self.note(line, text)
        if g.g(DEATHS) != deaths:
            raise Dead(self.what_happened(text))
        if "better have more light than from the brass lantern" in text:
            self.lamp_empty = True
        if (not g.g(LIT) and self.inhand("LAMP") and not self.is_on("LAMP")
                and line not in ("turn on lamp", "turn off lamp")):
            self.do("turn on lamp")
        if len(self.turns) > 6000:
            raise Stuck("too many moves")
        return text

    def note(self, line, text):
        g = self.g
        self.turns.append(dict(
            cmd=line, text=text, room=g.name(g.g(HERE)), hp=self.hp(), light=g.g(LIT),
            score=g.g(SCORE), moves=g.g(MOVES), leg=self.where))

    def what_happened(self, text):
        low, killer = text.lower(), None
        if any(x in low for x in ("troll", "thief", "stiletto", "axe")) or "last blow was too much" in low:
            if "troll" in low and self.enemy == "troll":
                killer = "troll"
            elif "thief" in low or "stiletto" in low:
                killer = "thief"
        if killer:
            return f"killed by the {killer}" + ("" if killer == self.where else f" ({self.where})")
        for sign, ending in ENDINGS:
            if sign in text:
                return f"{ending} ({self.where})"
        return f"died ({self.where})"

    # ---- his eyes ----------------------------------------------------------------------------------
    def at(self):
        return self.g.g(HERE)

    def wound(self):
        return -self.g.prop(ME, STRENGTH)

    def hp(self):                       # his strength
        return self.healthy() - self.wound()

    def healthy(self):
        return 2 + self.g.g(SCORE) // 70

    def inhand(self, o):
        return self.g.parent(O[o]) == ME

    def is_on(self, o):
        return self.g.attr(O[o], A["ON"])

    def loc(self, o):
        """The room that a thing is in, also when it's inside something else. 0 if it's nowhere."""
        g, x = self.g, O[o]
        while x and g.parent(x) not in (ROOMS, 0):
            x = g.parent(x)
        return x if g.parent(x) == ROOMS else 0

    def in_case(self, o):
        return self.g.parent(O[o]) == O["CASE"]

    def strength_of(self, enemy):       # only used for: is he awake? The game's text says so, too
        return self.g.prop(O[enemy.upper()], STRENGTH)

    # ---- light -------------------------------------------------------------------------------------
    def light(self):
        """The torch if he has it, because it burns for ever. Otherwise the lamp."""
        if self.inhand("TORCH"):
            if self.is_on("LAMP") and self.inhand("LAMP"):
                self.do("turn off lamp")
        elif self.inhand("LAMP"):
            if not self.is_on("LAMP") and "burned-out" in self.do("turn on lamp"):
                raise Lost("the lamp burned out")
        elif not self.g.g(LIT):
            raise Lost("no light")

    def has_light(self):
        return self.inhand("TORCH") or (self.inhand("LAMP") and self.is_on("LAMP"))

    def save_the_lamp(self):
        if self.inhand("LAMP") and self.is_on("LAMP") and self.g.attr(self.at(), A["ON"]):
            self.do("turn off lamp")

    # ---- walking -----------------------------------------------------------------------------------
    def step(self, door):
        if not self.g.g(LIT):
            self.light()
        self.do(door)

    def goto(self, room):
        """Walk there. Before every single step he looks at the map again, because anything may have happened."""
        for _ in range(400):
            here = self.at()
            if here == room:
                return
            if here == R["ALTAR"] and self.inhand("COFFIN"):
                self.do("pray")                             # the only way out with a coffin
                continue
            way = path(self.g, room, avoid=self.not_with_fire())
            outside = here not in MINE
            if (way and self.garlic_against_the_bat and outside and not self.inhand("GARLIC")
                    and R["BAT"] in [r for _, r in way] and self.loc("GARLIC") not in (0, room)):
                self.fetch("GARLIC")
            elif way is None and room in MINE and outside and self.inhand("TORCH"):
                if here != R["LIVING"]:                     # no way past the gas with a torch: leave it at home
                    self.goto(R["LIVING"])
                else:
                    self.do("put torch in case")
                    self.do("turn on lamp")
            elif way is None:
                raise Stuck(f"no way from {self.g.name(here)} to {self.g.name(room)}")
            else:
                door, next_room = way[0]
                if not self.g.attr(next_room, A["ON"]) and not self.has_light():
                    self.light()
                self.step(door)
        raise Stuck(f"walking to {self.g.name(room)}")

    def not_with_fire(self):
        """Never carry an open flame into the gas room."""
        fire = self.inhand("TORCH") or (self.inhand("CANDLES") and self.is_on("CANDLES"))
        return (R["GAS"],) if fire and self.keeps_fire_from_gas else ()

    # ---- things ------------------------------------------------------------------------------------
    def take(self, o, word=None):
        """Take a thing that is here. False if it isn't here."""
        room, heavy = self.at(), 0
        for _ in range(40):
            if self.inhand(o):
                return True
            if self.loc(o) != self.at():
                return False
            if self.g.parent(O[o]) == O["COFFIN"] and not self.g.attr(O["COFFIN"], A["OPEN"]):
                self.do("open coffin")
            text = self.do("take " + (word or called(o)))
            if "load is too heavy" in text:
                if self.wound() > 0:                        # hurt, he can carry less
                    self.rest()
                    self.goto(room)
                    continue
                heavy += 1
                if heavy == 3:
                    raise Stuck(f"too heavy: {called(o)}")
            elif "too dark" in text:
                if self.lamp_empty:
                    raise Lost("the lamp burned out")
                self.light()
        raise Stuck(f"can't take the {called(o)}")

    def drop(self, o):
        if self.inhand(o):
            self.do("drop " + called(o))

    def fetch(self, o):
        """Go to where a thing is, and take it."""
        for _ in range(12):
            if self.inhand(o):
                return
            room = self.loc(o)
            if not room:
                raise Lost(f"the {called(o)} is gone")
            if self.g.parent(O[o]) == O["THIEF"]:           # he throws worthless things away after a few rooms
                self.do("wait")
                continue
            self.goto(room)
            self.take(o)
        if not self.inhand(o):
            raise Stuck(f"can't fetch the {called(o)}")

    def stow(self):
        """Home, and everything valuable into the glass case, except what he still needs as a tool."""
        self.goto(R["LIVING"])
        self.save_the_lamp()
        for o in TREASURES:
            if self.inhand(o) and o not in self.still_needed():
                self.do(f"put {called(o)} in case")

    def still_needed(self):
        tools = set()
        if "mine" not in self.legs_done or not all(self.in_case(o) for o in TREASURES if o != "TORCH"):
            tools.add("TORCH")
        if "rainbow" not in self.legs_done:
            tools.add("SCEPTRE")
        if not self.g.parent(O["BAUBLE"]):
            tools.add("CANARY")
        return tools

    # ---- danger: rules.py replaces these four --------------------------------------------------------
    def must_leave(self, enemy):
        return False

    def rest(self):
        while self.wound() > 0:
            self.do("wait")

    def after_each_step(self):
        pass

    def what_to_do(self, coal_to_diamond):
        return coal_to_diamond

    # ---- fighting ----------------------------------------------------------------------------------
    def battle(self, enemy):
        g, foe = self.g, O[enemy.upper()]
        weapon = "SWORD" if enemy == "troll" else "KNIFE"
        lair = R["TROLL_ROOM"] if enemy == "troll" else R["TREASURE"]
        out = "south" if enemy == "troll" else "down"
        self.enemy = enemy
        while g.parent(foe):
            if (not self.loc(weapon) and not self.inhand(weapon) or g.parent(O[weapon]) == O["THIEF"]
                    or enemy == "troll" and self.loc(weapon) == R["TREASURE"]):
                weapon = self.another_weapon(weapon)
            if self.at() != lair:
                if self.wound() > 0:
                    self.rest()
                if self.loc(weapon) != lair:
                    self.fetch(weapon)
                if self.at() == R["LIVING"] and enemy == "troll" and not g.attr(O["TRAPDOOR"], A["OPEN"]):
                    self.do("open trap door")
                self.goto(lair)
            elif self.strength_of(enemy) > 0 and self.must_leave(enemy):
                self.step(out)
                self.rest()
            elif not self.inhand(weapon):
                if g.parent(O[weapon]) == lair:
                    self.do("take " + called(weapon))
                else:
                    self.fetch(weapon)
            elif enemy == "thief" and self.inhand("EGG") and self.strength_of(enemy) > 0:
                self.do("give egg to thief")
            else:
                self.do(f"attack {enemy} with {called(weapon)}")
                if "can't see any " + enemy in g.text:      # he has slipped away: go out and come in again
                    self.step(out)
        self.enemy = None

    def another_weapon(self, gone):
        for o in ("SWORD", "KNIFE", "AXE", "STILETTO"):
            if o != gone and self.loc(o) and self.g.parent(O[o]) not in (O["THIEF"], O["TROLL"]):
                return o
        raise Lost("no weapon left")

    # ---- the plan ----------------------------------------------------------------------------------
    LEGS = ["surface", "troll", "maze",
            "painting", "temple", "rainbow",
            "dam", "hades", "boat", "mine"]

    def run(self):
        """One whole game, from the open field to the last room, or as far as he gets."""
        try:
            self.route()
            self.result, self.cause = "no end", "no end"
            if "Inside the Barrow" in self.g.text:
                self.result = self.cause = "won"
        except Dead as end:
            self.result, self.cause = "died", str(end)
        except Lost as end:
            self.result, self.cause = "lost", f"lost: {end}"
        except Stuck as end:
            self.result, self.cause = "stuck", f"stuck: {end}"
        return self

    def route(self):
        for leg in ("surface", "troll", "maze"):
            self.leg(leg)
        todo = self.LEGS[3:]
        while todo or "thief" not in self.legs_done:
            strong = self.healthy() >= 5
            ready = [leg for leg in todo if self.ready(leg)]
            if "thief" not in self.legs_done and (strong or not ready):
                self.leg("thief")
                continue
            if not ready:
                raise Lost("nothing left to do but " + ", ".join(todo))
            try:
                self.leg(ready[0])
                todo.remove(ready[0])
            except Robbed as end:
                if "thief" in self.legs_done:
                    raise Lost("the diamond is gone") from end
                self.leg("thief")
        self.finish()

    def ready(self, leg):
        """Some trips have to wait for others."""
        # the way home from the river is over the rainbow
        if leg == "boat" and "rainbow" not in self.legs_done:
            return False
        tool = dict(mine="TORCH", rainbow="SCEPTRE").get(leg)
        if tool and "thief" not in self.legs_done:
            return self.inhand(tool) or self.loc(tool) == R["LIVING"]
        return True

    def leg(self, name):
        self.where = name
        if name not in ("surface", "troll") and self.wound() > 0:
            self.rest()
        getattr(self, "leg_" + name)()
        self.legs_done.append(name)

    def leg_surface(self):
        self.goto(R["TREE"])
        self.take("EGG")
        self.goto(R["BEHIND"])
        for line in ("open window", "west", "open sack"):
            self.do(line)
        self.take("GARLIC")
        self.do("west")
        self.take("LAMP")
        for line in ("open case", "drop garlic", "east", "turn on lamp", "up"):
            self.do(line)
        self.take("ROPE")
        self.take("KNIFE")
        for line in ("down", "turn off lamp", "west", "drop rope"):
            self.do(line)
        self.take("SWORD")

    def leg_troll(self):
        self.drop("KNIFE")
        for line in ("move rug", "open trap door", "turn on lamp", "down"):
            self.do(line)
        self.battle("troll")
        # bait: only the thief can open it
        self.do("drop egg")

    def leg_maze(self):
        self.goto(R["SKELETON_MAZE"])
        self.take("COINS")
        self.goto(R["CYCLOPS_ROOM"])
        self.do("ulysses")
        self.stow()
        self.drop_weapons("SWORD", "KNIFE", "AXE")
        if not self.g.attr(O["TRAPDOOR"], A["OPEN"]):
            self.do("open trap door")

    def drop_weapons(self, *weapons):
        for o in weapons:
            self.drop(o)

    def leg_painting(self):
        self.goto(R["GALLERY"])
        self.take("PAINTING")
        self.stow()

    def leg_temple(self):
        self.goto(R["LIVING"])
        self.drop_weapons("SWORD", "KNIFE", "AXE", "STILETTO")      # the coffin needs all his strength
        self.fetch("ROPE")
        self.goto(R["DOME"])
        self.do("tie rope to railing")
        self.do("down")
        self.take("TORCH")
        self.light()
        self.goto(R["EGYPT"])
        self.take("COFFIN")
        self.do("open coffin")
        self.goto(R["ALTAR"])
        self.do("pray")
        self.goto(R["LIVING"])
        self.take("SCEPTRE")
        self.stow()

    def leg_rainbow(self):
        self.fetch("SCEPTRE")
        self.goto(R["END_RAINBOW"])
        self.do("wave sceptre")             # now the rainbow is solid
        self.take("POT", "pot")
        self.legs_done.append("rainbow")    # so that he puts the sceptre away, too
        self.stow()
        self.legs_done.pop()

    def leg_dam(self):
        self.goto(R["LIVING"])
        self.goto(R["DAM_LOBBY"])
        self.take("MATCH")
        self.goto(R["MAINT"])
        self.take("WRENCH")
        self.take("SCREWDRIVER")
        self.do("push yellow button")
        self.goto(R["DAM"])
        self.do("turn bolt with wrench")
        self.drop("WRENCH")
        for _ in range(12):                 # wait until the lake is empty
            if self.g.g(LOW_TIDE):
                break
            self.do("wait")
        self.goto(R["RESERVOIR"])
        self.take("TRUNK")
        self.stow()
        self.drop("SCREWDRIVER")
        self.drop("MATCH")

    def leg_hades(self):
        self.goto(R["LIVING"])
        self.fetch("MATCH")
        self.goto(R["TEMPLE"])
        self.take("BELL")
        self.goto(R["ALTAR"])
        self.take("BOOK")
        self.take("CANDLES")
        if self.is_on("CANDLES"):
            self.do("extinguish candles")
        self.goto(R["HADES"])
        for line in ("ring bell", "take candles", "light match", "light candles with match", "read black book"):
            self.do(line)
        if not self.g.g(SPIRITS_GONE):
            raise Lost("the ghosts are still there")
        self.do("south")
        self.take("SKULL")
        self.drop("BOOK")
        self.goto(R["ROUND"])
        self.do("east")
        for _ in range(3):
            if self.g.attr(O["BAR"], A["SACRED"]):
                self.do("echo")
        self.goto(R["LOUD"])
        self.take("BAR")
        self.drop("CANDLES")
        self.stow()

    def leg_boat(self):
        self.goto(R["RES_NORTH"])
        self.take("PUMP")
        self.goto(R["DAM_BASE"])
        for line in ("inflate plastic with pump", "drop pump", "board boat", "launch"):
            self.do(line)
        for _ in range(20):                 # the river carries him down
            if self.at() == R["RIVER4"]:
                break
            self.do("look")
        self.take("BUOY")
        for line in ("east", "get out of boat", "open buoy"):
            self.do(line)
        self.take("EMERALD")
        self.drop("BUOY")
        self.take("SHOVEL")
        self.goto(R["SANDY_CAVE"])
        for _ in range(4):                  # a fifth time would bury him
            if self.g.attr(O["SCARAB"], A["HIDDEN"]):
                self.do("dig sand with shovel")
        self.take("SCARAB")
        self.drop("SHOVEL")
        self.goto(R["LIVING"])
        self.stow()

    # ---- the coal mine -----------------------------------------------------------------------------
    def has_diamond(self):
        return self.g.parent(O["DIAMOND"]) not in (0, O["MACHINE"], O["BASKET"], O["THIEF"])

    def pack_for_the_mine(self):
        self.fetch("GARLIC")

    def leg_mine(self):
        """Coal in, diamond out. The torch goes down a shaft in a basket, because the last passage is so narrow."""
        if not self.has_diamond():
            self.goto(R["LIVING"])
            self.pack_for_the_mine()
            self.fetch("MATCH")
            if self.loc("SCREWDRIVER") not in MINE:
                self.fetch("SCREWDRIVER")
        if self.loc("TRIDENT") == R["ATLANTIS"]:
            self.goto(R["ATLANTIS"])
            self.take("TRIDENT")
        if self.loc("JADE") == R["BAT"]:
            self.goto(R["BAT"])
            self.take("JADE")
        if not self.has_diamond():
            self.goto(R["SHAFT"])
            self.empty_the_basket("DIAMOND", "TORCH", "SCREWDRIVER", "COAL")
        if not self.has_diamond():
            self.fill_the_basket()
            self.crawl_through()
            fled = self.at_the_machine()
            self.climb_out()
            if not self.has_diamond() or fled:
                self.stow()
                raise Robbed
        if self.loc("BRACELET") == R["GAS"]:
            self.goto(R["GAS"])
            self.take("BRACELET")
        self.legs_done.append("mine")       # so that he puts the torch away, too
        self.stow()
        self.legs_done.pop()
        for o in ("GARLIC", "SCREWDRIVER", "MATCH"):
            self.drop(o)

    def empty_the_basket(self, *things):
        for o in things:
            if self.g.parent(O[o]) == O["BASKET"] and self.loc(o) == R["SHAFT"]:
                self.take(o)

    def fill_the_basket(self):
        if not self.inhand("TORCH"):
            if self.g.parent(O["THIEF"]) or not self.loc("TORCH"):
                raise Robbed
            self.fetch("TORCH")
            self.goto(R["SHAFT"])
        for line in ("turn on lamp", "raise basket", "put torch in basket"):
            self.do(line)
        if self.inhand("SCREWDRIVER"):
            self.do("put screwdriver in basket")
        self.goto(R["GAS"])
        self.take("BRACELET")
        if self.loc("COAL") not in (0, R["MACHINE_ROOM"], R["DRAFTY"], R["TIMBER"]):
            self.goto(self.loc("COAL"))
            self.take("COAL")
        self.goto(R["SHAFT"])
        if self.inhand("COAL"):
            self.do("put coal in basket")
        self.do("lower basket")

    def crawl_through(self):
        """Through the narrow passage with empty hands. The lamp stays behind, burning."""
        self.goto(R["TIMBER"])
        for x in self.g.children(ME):
            if self.g.prop(x, SIZE) > 4:
                self.do("drop " + called(THING[x]))
        self.do("west")
        self.take("TORCH")
        for o in ("SCREWDRIVER", "COAL"):
            if self.loc(o) == self.at():
                self.take(o)
        self.do("south")

    def at_the_machine(self):
        """True if he had to run."""
        coal_to_diamond = [
            "open machine", "put coal in machine",
            "close machine",
            "turn switch with screwdriver",
            "open machine", "take diamond"]
        for step in self.what_to_do(coal_to_diamond):
            self.do(step)
            self.after_each_step()
            if self.at() != R["MACHINE_ROOM"]:
                return True
        self.do("north")
        for o in ("DIAMOND", "TORCH", "SCREWDRIVER"):
            if self.inhand(o):
                self.do(f"put {called(o)} in basket")
        self.do("east")
        return False

    def climb_out(self):
        for x in self.g.children(R["TIMBER"]):
            if x in THING and x != O["TIMBERS"]:
                self.take(THING[x])
        self.goto(R["SHAFT"])
        self.do("raise basket")
        self.empty_the_basket("DIAMOND", "TORCH", "SCREWDRIVER")
        self.light()
        self.goto(R["SLIDE"])
        self.do("down")

    # ---- the thief, and the end --------------------------------------------------------------------
    def leg_thief(self):
        g, egg = self.g, O["EGG"]
        self.goto(R["LIVING"])
        self.fetch("KNIFE")
        if self.wound() > 0:
            self.rest()
        if self.loc("EGG") not in (0, R["TREASURE"]) and g.parent(egg) != O["THIEF"] and not g.attr(egg, A["OPEN"]):
            self.fetch("EGG")               # he hasn't stolen it yet: bring it to him
        self.battle("thief")
        while any(g.parent(O[o]) == R["TREASURE"] for o in TREASURES):
            for o in [o for o in TREASURES if g.parent(O[o]) == R["TREASURE"]]:
                load = 5 + sum(self.weight(x) for x in g.children(ME)) + self.weight(O[o])
                if load <= 95 and len(g.children(ME)) < 7:
                    self.goto(R["TREASURE"])
                    self.take(o)
            self.stow_loot()
            self.goto(R["TREASURE"])
        self.stow_loot()
        if not self.inhand("CANARY"):
            if g.parent(O["CANARY"]) == egg:
                self.goto(self.loc("EGG"))
                self.do("take canary")
            if not self.inhand("CANARY"):
                raise Lost("the golden bird is gone")
        self.goto(R["PATH"])
        self.do("wind canary")
        self.take("BAUBLE")
        self.stow()

    def weight(self, x):
        return self.g.prop(x, SIZE) + sum(self.weight(inside) for inside in self.g.children(x))

    def stow_loot(self):
        self.goto(R["LIVING"])
        self.drop("KNIFE")
        if self.inhand("EGG") and self.g.parent(O["CANARY"]) == O["EGG"]:
            self.do("take canary")
        self.stow()

    def finish(self):
        self.where = "finish"
        for o in TREASURES:
            if not self.in_case(o):
                self.fetch(o)
        self.goto(R["LIVING"])
        for o in TREASURES:
            if self.inhand(o):
                self.do(f"put {called(o)} in case")
        if self.g.g(SCORE) != 350:
            raise Stuck(f"{self.g.g(SCORE)} points at the end")
        self.goto(R["WEST_HOUSE"])
        self.do("sw")
        self.do("west")


THING = {n: o for o, n in O.items()}
