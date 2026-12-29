"""The box with a slot: push in a line, and the answer comes out. (Python's side of zm.c)"""
import ctypes as C
import hashlib
import os
from pathlib import Path

from build_box import NAME, PYTHON
from get_zork import SHA256

HERE = Path(__file__).resolve().parent
ZORK = Path(os.environ.get("ZORK", HERE / "zork1.z3"))

if not (HERE / NAME).exists():
    raise SystemExit(f"The box isn't built yet. Type: {PYTHON} build_box.py")
if not ZORK.exists():
    raise SystemExit(f"The game isn't here yet. Type: {PYTHON} get_zork.py")
# The box trusts the game file, so it only gets the two that we know: Zork, and the Zork of step 8 with one line changed.
KNOWN = {SHA256, "07eb4a9cf85dfd4749b7422fe950c44e577044dafbd06c17e46799ee83233c10"}
if hashlib.sha256(ZORK.read_bytes()).hexdigest() not in KNOWN:
    raise SystemExit(f"{ZORK.name} isn't the Zork that this box was made for. Move it away and type: {PYTHON} get_zork.py")


class Die(C.Structure):
    _fields_ = [("pc", C.c_uint32), ("caller", C.c_uint32),
                ("sides", C.c_uint16), ("fell", C.c_uint16)]


zm = C.CDLL(str(HERE / NAME))
for name, gives, takes in [
    ("zm_load", C.c_int, [C.c_char_p]),
    ("zm_new", C.c_void_p, [C.c_int, C.c_uint64]),
    ("zm_free", None, [C.c_void_p]),
    ("zm_copy", None, [C.c_void_p, C.c_void_p]),
    ("zm_seed", None, [C.c_void_p, C.c_int, C.c_uint64]),
    ("zm_step", C.c_int, [C.c_void_p, C.c_char_p]),
    ("zm_out", C.c_char_p, []),
    ("zm_err", C.c_char_p, [C.c_void_p]),
    ("zm_size", C.c_int, []),
    ("zm_rb", C.c_int, [C.c_void_p, C.c_int]),
    ("zm_global", C.c_int, [C.c_void_p, C.c_int]),
    ("zm_parent", C.c_int, [C.c_void_p, C.c_int]),
    ("zm_child", C.c_int, [C.c_void_p, C.c_int]),
    ("zm_sibling", C.c_int, [C.c_void_p, C.c_int]),
    ("zm_attr", C.c_int, [C.c_void_p, C.c_int, C.c_int]),
    ("zm_setattr", None, [C.c_void_p, C.c_int, C.c_int, C.c_int]),
    ("zm_prop", C.c_int, [C.c_void_p, C.c_int, C.c_int]),
    ("zm_propaddr", C.c_int, [C.c_void_p, C.c_int, C.c_int]),
    ("zm_move", None, [C.c_void_p, C.c_int, C.c_int]),
    ("zm_nlog", C.c_int, [C.c_void_p]),
    ("zm_log", C.POINTER(Die), [C.c_void_p]),
    ("zm_objname", C.c_int, [C.c_void_p, C.c_int, C.c_char_p]),
]:
    f = getattr(zm, name)
    f.restype, f.argtypes = gives, takes

try:
    where = os.path.relpath(ZORK)       # short, because some Windows can't open a long path with special letters
except ValueError:
    where = str(ZORK)
if zm.zm_load(where.encode()) < 0:
    raise SystemExit(f"{ZORK.name} isn't a game that this box can play.")

OURS, FROTZ = 0, 1          # whose dice: ours, or the ones of Frotz (for step2_frotz.py)
ME = 44                     # the hero himself is thing number 44


class Game:
    """One game. Everything that happens in it is one block of memory."""

    def __init__(self, seed=1, dice=OURS):
        self.block = zm.zm_new(dice, seed)
        self.over = False
        self.text = self._run(None)

    def _run(self, line):
        state = zm.zm_step(self.block, line)
        if state == 3:
            raise RuntimeError(f"the box stopped: {zm.zm_err(self.block).decode()}")
        self.over = state == 2
        return zm.zm_out().decode("latin-1")

    def do(self, line):
        self.text = self._run(line.encode())
        return self.text

    def copy_from(self, other, seed=None):
        """Become the other game, exactly as it stands. With a seed: from here on with new dice."""
        zm.zm_copy(self.block, other.block)
        self.text, self.over = other.text, other.over
        if seed is not None:
            zm.zm_seed(self.block, OURS, seed)
        return self

    def __del__(self):
        if getattr(self, "block", None):
            zm.zm_free(self.block)
            self.block = None

    # looking inside
    def g(self, n):              # the number in drawer n
        return zm.zm_global(self.block, n)

    def parent(self, thing):     # what is this thing in?
        return zm.zm_parent(self.block, thing)

    def children(self, thing):   # what is in this thing?
        found, x = [], zm.zm_child(self.block, thing)
        while x:
            found.append(x)
            x = zm.zm_sibling(self.block, x)
        return found

    def attr(self, thing, n):    # is mark n on this thing?
        return zm.zm_attr(self.block, thing, n)

    def prop(self, thing, n):    # what does note n on this thing say?
        return zm.zm_prop(self.block, thing, n)

    def name(self, thing):
        text = C.create_string_buffer(300)
        zm.zm_objname(self.block, thing, text)
        return text.value.decode("latin-1")

    def dice(self):              # the dice of the last move: (sides, what fell)
        log = zm.zm_log(self.block)
        return [(log[i].sides, log[i].fell) for i in range(zm.zm_nlog(self.block))]


def words(text):
    """The game's answer in one line, without its prompt."""
    return " ".join(text.split()).rstrip(" >")


def dice_of(number):
    """Each game number gets a starting number for its dice. Change this line, and all the games change."""
    return (number * 0x9E3779B97F4A7C15 + 0x1234567) % 2**64
