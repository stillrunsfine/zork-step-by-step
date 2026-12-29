"""Turns zm.c into something Python can load. You type: python3 build_box.py

It needs a C compiler and tries cc, clang and gcc, then the one that comes with "pip install ziglang".
"""
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = {"win32": "zm.dll", "darwin": "libzm.dylib"}.get(sys.platform, "libzm.so")
PYTHON = "python" if sys.platform == "win32" else "python3"      # what you type for Python on this computer

HELP = f"""
No C compiler worked here. One of these puts one on your computer:
  Mac      xcode-select --install
  Linux    sudo apt install gcc      (or your system's word for it)
  Windows  python -m pip install ziglang
Then type this again: {PYTHON} build_box.py"""


def compilers():
    for name in ("cc", "clang", "gcc"):
        if shutil.which(name):
            yield [name]
    yield [sys.executable, "-m", "ziglang", "cc"]


def build():
    if sys.maxsize < 2**32:
        sys.exit("This is a 32-bit Python, and the box needs a 64-bit one. Get the 64-bit Python from python.org.")
    flags = ["-O3", "-shared", "-o", NAME, "zm.c"]
    if sys.platform != "win32":
        flags.insert(0, "-fPIC")
    said = []
    for cc in compilers():
        if "ziglang" in cc and importlib.util.find_spec("ziglang"):
            print("Building the box with ziglang. The first time, that takes two or three minutes,\n"
                  "and nothing moves on the screen. That's normal. Please wait.", flush=True)
        done = subprocess.run(cc + flags, cwd=HERE, capture_output=True, text=True)
        if done.returncode == 0 and (HERE / NAME).exists():
            print("built", NAME, "with", "ziglang" if "ziglang" in cc else cc[0])
            return
        said.append((done.stderr or "it said nothing").strip().splitlines()[-1])
    print("\n".join(said))
    sys.exit(HELP)


if __name__ == "__main__":
    build()
