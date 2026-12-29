"""Fetches the game Zork I into this folder. You type: python3 get_zork.py

The game comes from the repository that its owner made open source: github.com/historicalsource/zork1
We take one fixed version of it, so that you get exactly the file that these scripts were made for.
"""
import hashlib
import subprocess
import sys
import urllib.request
from pathlib import Path

from build_box import PYTHON

HERE = Path(__file__).resolve().parent
VERSION = "97b7b3d68c075dd9af7da499c3e9690ada3471fd"
PAGE = "https://github.com/historicalsource/zork1/blob/" + VERSION + "/COMPILED/zork1.z3"
FROM = "https://raw.githubusercontent.com/historicalsource/zork1/" + VERSION + "/"
SIZE = 86838
SHA256 = "37084966477dff679282de42974b2077156b1bd68fad92a65d4ea94d8eb64d79"

HELP = f"""
The game could not be fetched ({{why}}).
You can do it by hand:
  1. Open this page in your browser: {PAGE}
  2. Press the download button (its name is "Download raw file").
  3. Put the file zork1.z3 into this folder: next to get_zork.py.
  4. Type this again: {PYTHON} get_zork.py   It then checks the file."""


def fetch(name):
    """First with Python, then with curl, because some Pythons can't check web addresses on a new computer."""
    try:
        with urllib.request.urlopen(FROM + name, timeout=30) as answer:
            return answer.read()
    except OSError as error:
        why = error
    try:
        done = subprocess.run(["curl", "-fsSL", FROM + name], capture_output=True, timeout=60)
        if done.returncode == 0:
            return done.stdout
    except (OSError, subprocess.TimeoutExpired):
        pass
    sys.exit(HELP.format(why=why))


def is_right(data):
    return len(data) == SIZE and hashlib.sha256(data).hexdigest() == SHA256


def main():
    game = HERE / "zork1.z3"
    if game.exists():
        if not is_right(game.read_bytes()):
            sys.exit(f"There is a zork1.z3 here, but it isn't the right one ({game.stat().st_size:,} bytes, and the game has {SIZE:,}).\n"
                     f"Move it away and type this again: {PYTHON} get_zork.py")
        print("zork1.z3 is already here, and it's the right one.")
    else:
        data = fetch("COMPILED/zork1.z3")
        if not is_right(data):
            sys.exit(HELP.format(why=f"what came isn't the right file: {len(data):,} bytes, and the game has {SIZE:,}"))
        game.write_bytes(data)
        print(f"zork1.z3 is here: {SIZE:,} bytes.")
    print("Its licence is in ZORK-LICENSE.txt: MIT, Microsoft 2025.")


if __name__ == "__main__":
    main()
