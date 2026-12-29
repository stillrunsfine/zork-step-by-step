"""Six rules that keep him alive. Each hero has all the rules of the one before him, and one more.

    play(1227, rules=0)     without any of them: the troll kills him
    play(1227)              with all six: he comes home
"""
from hero import *


class Hero1(Hero):
    """Rule 1. When you're weak, leave the fight."""

    def must_leave(self, enemy):
        return self.hp() <= 3


class Hero2(Hero1):
    """Rule 2. With the troll, don't ask: am I weak? Ask: am I hurt?"""

    def must_leave(self, enemy):
        if enemy == "troll":
            return self.wound() > 0
        return self.hp() <= 3


class Hero3(Hero2):
    """Rule 3. Rest where the thief never shows himself."""

    def rest(self):
        g = self.g
        safe = nearest(g,
            lambda room: g.attr(room, A["ON"]))
        self.goto(safe)
        while self.wound() > 0:
            self.do("wait")


class Hero4(Hero3):
    """Rule 4. After every step at the machine: is there still light?"""

    def after_each_step(self):
        g = self.g
        if not g.g(LIT):
            self.do("light match")
            self.do("north")
            self.do("east")


class Hero5(Hero4):
    """Rule 5. The passage is narrow, so put down the screwdriver."""

    def after_each_step(self):
        g = self.g
        if not g.g(LIT):
            self.do("light match")
            self.do("north")
            self.do("drop screwdriver")
            self.do("east")


class Hero6(Hero5):
    """Rule 6. Don't start from the top. Look at what's there."""

    def what_to_do(self, coal_to_diamond):
        g = self.g
        if g.parent(O["DIAMOND"]) == O["MACHINE"]:
            steps = ["open machine", "take diamond"]
        else:
            steps = coal_to_diamond
        return steps


class Forgetful(Hero6):
    """The one for you: he forgets the garlic, and nobody has told him about fire and gas."""
    garlic_against_the_bat = False
    keeps_fire_from_gas = False

    def pack_for_the_mine(self):
        pass


class Remembers(Forgetful):
    def pack_for_the_mine(self):
        self.fetch("GARLIC")


HEROES = [Hero, Hero1, Hero2, Hero3, Hero4, Hero5, Hero6]


def play(number, rules=6):
    """One whole game. The same number is always the same game."""
    return HEROES[rules](number).run()
