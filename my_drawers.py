"""Which drawers are switches? You type: python3 my_drawers.py

Plays one whole game, and lists every drawer that goes from 0 to 1 once and stays there.
"""
from box import words
from rules import Hero6

hero = Hero6(0)
g = hero.g
type_it = g.do                      # the real slot
changes = {n: [] for n in range(240)}


def snap():
    return [g.g(n) for n in range(240)]


def type_and_watch(line):
    before = snap()
    answer = type_it(line)
    for n, (old, new) in enumerate(zip(before, snap())):
        if old != new:
            changes[n].append((old, new, line, words(answer)))
    return answer


g.do = type_and_watch               # from now on, we look over his shoulder
print("How it ended:", hero.run().cause)
for n, found in changes.items():
    if len(found) == 1 and found[0][:2] == (0, 1):
        old, new, line, answer = found[0]
        print(f"{n:4d}  {line:24s} {answer[:60]}")
