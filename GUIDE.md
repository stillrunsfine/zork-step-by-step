# The full guide: get your own Zork player running

This guide goes with the video "How to Make a Bot That Plays a Game: Zork, Step by Step".
<!-- VIDEO-LINK: put the link to the video into the line above when it's public -->
It takes you from an empty computer to a program that wins Zork, and then to rules of your own.
Don't read all of it. Jump to the part you need.

## Contents

- [1. The short start](#1-the-short-start)
- [2. Getting ready](#2-getting-ready)
  - [Never used a terminal? Start here](#never-used-a-terminal-start-here)
  - [Windows](#windows)
  - [Mac](#mac)
  - [Linux](#linux)
  - [Are you ready?](#are-you-ready)
  - [How to change a file](#how-to-change-a-file)
- [3. The eight steps](#3-the-eight-steps)
  - [First, get the game](#first-get-the-game)
  - [Step 1: the file](#step-1-the-file)
  - [Step 2: the box](#step-2-the-box)
  - [Step 3: his eyes](#step-3-his-eyes)
  - [Step 4: the map](#step-4-the-map)
  - [Step 5: the plan](#step-5-the-plan)
  - [Step 6: teach him not to die](#step-6-teach-him-not-to-die)
  - [Step 7: dice, copies, and many games](#step-7-dice-copies-and-many-games)
  - [Step 8: change one line of Zork](#step-8-change-one-line-of-zork)
- [4. Make it your own](#4-make-it-your-own)
  - [Your first rule: the bat and the garlic](#your-first-rule-the-bat-and-the-garlic)
  - [A rule that isn't in the video](#a-rule-that-isnt-in-the-video)
  - [Find out what a drawer means](#find-out-what-a-drawer-means)
  - [Change the plan](#change-the-plan)
  - [Ask Zork a question of your own](#ask-zork-a-question-of-your-own)
  - [Take another line out of Zork](#take-another-line-out-of-zork)
- [5. How the pieces fit](#5-how-the-pieces-fit)
- [6. When something goes wrong](#6-when-something-goes-wrong)
- [7. Still stuck?](#7-still-stuck)

---

## 1. The short start

You have Python 3.9 or newer, a C compiler, and a terminal open in this folder? Then this is all it takes:

```sh
python3 get_zork.py
python3 build_box.py
python3 step2.py
```

A hero runs through Zork and types 500 things without looking. At the end, you see how many points he got.
That's steps 1 and 2 of the video.

On Windows, type `python` instead of `python3`, here and everywhere else in this guide.

If you didn't understand a word of that, no problem. The next part starts from zero.

---

## 2. Getting ready

You need three things: Python, a C compiler, and this folder.

- **Python** is the language that most of this is written in. The program that runs it is also called Python.
- **A C compiler** is a program that turns code written in another language, C, into something your computer can run.
  You need it once, in step 2.
- **The folder** is what you see on GitHub, the website where this code lives: a handful of small files.
  You can get it as a ZIP. That's one file with the whole folder packed into it.

<!-- WINDOWS-STATUS: change this paragraph when somebody has run it on a Windows computer at home -->
All eight steps were tested on Windows, Mac and Linux, with Python 3.9 to 3.14, and on Linux with 3.15, too.
On Windows, that was on GitHub's test machines, not yet on somebody's own computer at home. If something looks different
on yours, please [tell us](#7-still-stuck).

### Never used a terminal? Start here

A terminal is a window where you type one line, press Enter, and the computer answers in the same window.
That's all it is. In this guide, a line that you type looks like this:

```sh
python3 step1.py
```

And what the computer answers looks like this. Three dots mean that we left something out:

```text
86838 3
```

Five things that help:

- Type or copy one line at a time, and press Enter after each one.
- To paste into a terminal, use Ctrl+V on Windows, Cmd+V on a Mac, and Ctrl+Shift+V on Linux.
- The up arrow brings back the last line you typed, so you don't have to type it again.
- When the computer is done, you see the prompt again. That's the short text in front of the cursor.
  If there's no prompt, it's still working.
- Ctrl+C stops a program. On a Mac, it's Ctrl+C, too, not Cmd+C. You can't break anything with it here.

Now pick your computer: [Windows](#windows), [Mac](#mac) or [Linux](#linux).

### Windows

**1. Open a terminal.** Press the Windows key, type `powershell`, and press Enter.
*You see* a window with a line that starts with `PS C:\Users\` and ends with `>`. That's the prompt.

**2. Check whether you have Python.** Type:

```sh
python --version
```

*You see* `Python 3.` and another number. If that second number is 9 or higher, go on to point 4.
If you see something else, or if the Microsoft Store opens, do point 3.

**3. Install Python.** Get the **Python install manager**. It's free, and there are two places for the same thing:

- the [Microsoft Store](https://apps.microsoft.com/detail/9NQ7512CXL7T), or
- [python.org/downloads](https://www.python.org/downloads/)

Install it, close the terminal, open a new one, and type `python --version` again. The first time, this can take a
moment, because it fetches Python itself. If it asks you whether it should change your PATH, you can say yes.
The PATH is the list of places where Windows looks for programs.
*You see* `Python 3.` and a number.

You may also find the older installer, called "Windows installer (64-bit)". That works, too. On its first page, check
the box that adds python.exe to PATH before you click Install.

> [!TIP]
> Always type `python`, not `python` one time and `py` the next. Both can be on the same computer and start two
> different Pythons, and what you install for one is missing in the other.

**4. Get a C compiler.** Type:

```sh
python -m pip install ziglang
```

This downloads about 100 MB. *You see*, in one of the last lines:

```text
Successfully installed ziglang-0.17.1
```

Your number may be newer.

**5. Get the folder.** Go to
[github.com/stillrunsfine/zork-step-by-step](https://github.com/stillrunsfine/zork-step-by-step), click the green
**Code** button, and then **Download ZIP**. Open your Downloads folder, right-click `zork-step-by-step-main.zip`, and
choose **Extract All...** Don't skip that. If you only double-click the ZIP, you can look at the files, but they won't run.

**6. Open a terminal in the folder.** In File Explorer, go into the new folder until you see `step1.py`. There may be a
folder inside a folder with the same name. Then click into the address bar at the top, type `powershell`, and press Enter.
*You see* a new terminal, and its prompt ends with `zork-step-by-step-main>`. Check it:

```sh
dir step1.py
```

*You see* a line with `step1.py` in it. If it says that the file can't be found, you're one folder too high or too low.

Now go to [Are you ready?](#are-you-ready)

### Mac

**1. Open a terminal.** Press Cmd+Space, type `terminal`, and press Enter.
*You see* a window with a line that ends with `%` or `$`. That's the prompt.

**2. Install Python and a C compiler, both at once.** Apple has a free package with both in it. Type:

```sh
xcode-select --install
```

*You see* a small window. Click **Install**, and wait until it says that it's done. That can take a while.
If you see this instead, you already have it:

```text
xcode-select: note: Command line tools are already installed. ...
```

**3. Check both.** Type these two lines:

```sh
python3 --version
cc --version
```

*You see* `Python 3.9.6` or something newer, and then a line that starts with `Apple clang version`.

**4. Get the folder.** Go to
[github.com/stillrunsfine/zork-step-by-step](https://github.com/stillrunsfine/zork-step-by-step), click the green
**Code** button, and then **Download ZIP**. If there's only a ZIP file in your Downloads folder, double-click it.
*You see* a folder named `zork-step-by-step-main`.

If you know git, you can use that instead:

```sh
git clone https://github.com/stillrunsfine/zork-step-by-step.git
```

**5. Go into the folder.** Type `cd`, then a space, but don't press Enter yet. Drag the folder from the Finder into the
terminal window. Its name appears behind `cd`. Now press Enter. If your Mac asks whether Terminal may use files in
your Downloads folder, allow it. Check where you are:

```sh
ls step1.py
```

*You see* `step1.py`. If you see `No such file or directory`, you're in the wrong folder.

Now go to [Are you ready?](#are-you-ready)

### Linux

**1. Open a terminal.** On many systems, that's Ctrl+Alt+T. Otherwise, look for "Terminal" among your programs.

**2. Install Python and a C compiler.** Use the line for your system. `sudo` means that you do it as the owner of the computer:

```sh
sudo apt install python3 gcc        # Ubuntu, Debian, Mint
sudo dnf install python3 gcc        # Fedora
sudo pacman -S python gcc           # Arch
```

It asks for your password. You don't see anything while you type it. That's normal. If it asks whether to go on, type `y`
and press Enter. *You see* the prompt again when it's done, and no line that starts with `E:` or `Error`.

**3. Check both:**

```sh
python3 --version
gcc --version
```

*You see* `Python 3.` with a second number of 9 or higher, and a line that starts with `gcc`.

**4. Get the folder, and go into it:**

```sh
git clone https://github.com/stillrunsfine/zork-step-by-step.git
cd zork-step-by-step
```

`git` is a program that fetches code. If you don't have it, click the green **Code** button on the
[GitHub page](https://github.com/stillrunsfine/zork-step-by-step) instead, and then **Download ZIP**. Right-click the ZIP in
your Downloads folder and unpack it. Then type `cd`, a space, and the name of the place, for example
`cd ~/Downloads/zork-step-by-step-main`. `cd` means: go into this folder.

Check where you are:

```sh
ls step1.py
```

*You see* `step1.py`.

### Are you ready?

In the terminal, inside the folder:

| On Windows, you type | On Mac and Linux, you type | You should see |
|---|---|---|
| `python --version` | `python3 --version` | `Python 3.` and a second number of 9 or higher |
| `dir step1.py` | `ls step1.py` | the name of the file, and no error |

If both are fine, go on to [the eight steps](#3-the-eight-steps). If not, look at
[When something goes wrong](#6-when-something-goes-wrong).

### How to change a file

You don't need this for the steps. You need it for the "Try this" parts, and for your own rules.
A program for changing text files is called an editor, and there's already a simple one on your computer:

| | You type, for example | To save |
|---|---|---|
| Windows | `notepad rules.py` | Ctrl+S |
| Mac | `open -e rules.py` | Cmd+S |
| Linux | `nano rules.py` | Ctrl+O, then Enter. Ctrl+X to leave |

- **Save before you run it.** If nothing has changed, you've probably forgotten that.
- **In Python, the spaces at the start of a line matter.** They say what belongs to what. Use the space bar, not the Tab key.
- **Keep a copy** before you change something: on Mac and Linux `cp rules.py rules-old.py`, on Windows
  `copy rules.py rules-old.py`. To go back, do it the other way around: `cp rules-old.py rules.py`.
- **Change it back** when you've tried something out. Otherwise, your numbers won't be the ones in this guide any more.

---

## 3. The eight steps

Three things before you start:

- **On Windows, type `python` wherever it says `python3` here.** Everything after it stays the same.
- The same number gives the same game on every computer. So you should see exactly the numbers in this guide.
  Where yours will be different, we say so.
- When we say how long something takes, we mean on our computer, which has 14 cores. A core is one worker inside a
  computer, and yours may have 4 or 8 of them. So give it more time.

### First, get the game

```sh
python3 get_zork.py
```

```text
zork1.z3 is here: 86,838 bytes.
Its licence is in ZORK-LICENSE.txt: MIT, Microsoft 2025.
```

If you've already done the short start, it says `zork1.z3 is already here, and it's the right one.` That's fine, too.

**What just happened?** You've downloaded Zork I, the version of 1988. It comes from the
[place on GitHub](https://github.com/historicalsource/zork1) where it became open source, which means that everybody may
read it and use it. The script, a small program, has also checked that it's exactly the right file. You need to do this
only once.

If your computer can't reach it, the script tells you how to do it by hand.

### Step 1: the file

*In the video: 0:46. It takes a moment.*

```sh
python3 step1.py
```

```text
86838 3
```

**What just happened?** Python opened the game, counted its bytes, and looked at the first one. A byte is a number from
0 to 255, and a file is just a long row of them. The whole game fits into 86,838 of them: the house, the troll,
the thief, and every word they say. The 3 says which kind of computer it was written for.

**Look at the code:** [`step1.py`](step1.py). Below a line that says what it's for, it's two lines long.

**Try this:** [Open the file](#how-to-change-a-file) and change the last line to this. Then run it again, and you see the
first 16 bytes:

```python
print(list(game[:16]))
```

```text
[3, 0, 0, 119, 75, 84, 80, 213, 56, 153, 3, 230, 2, 176, 44, 18]
```

### Step 2: the box

*In the video: 1:12. A second on Mac and Linux. On Windows, two or three minutes, but only the first time.*

```sh
python3 build_box.py
```

```text
built libzm.dylib with cc
```

On Linux it says `libzm.so`, and on Windows `zm.dll`. On Windows, you first see this:

```text
Building the box with ziglang. The first time, that takes two or three minutes,
and nothing moves on the screen. That's normal. Please wait.
```

**What just happened?** Zork was written for a computer that never existed, the Z-machine. The file
[`zm.c`](zm.c) is a program that pretends to be one. You've just turned it into something that Python can load.
We call it the box.

Now put a hero into it:

```sh
python3 step2.py
```

```text
...
West of House
You are standing in an open field west of a white house, with a boarded front door.
There is a small mailbox here.

>open mailbox
Opening the small mailbox reveals a leaflet.
...
This was hero number 4,711. At his best, he had 5 of 350 points.
To see him again, type: python3 step2.py hero 4711
```

A lot of text runs through the window. That's fine. The last two lines are the ones you want.
**Your number and your points will be different**, because each hero does something else.

**What just happened?** The hero has a list of 20 things to say, picks one without looking, pushes it into the box, and
does that 500 times. He gets a number, so that you can bring him back.
[Tell us in the comments of the video](#7-still-stuck) how many points yours got.

**Look at the code:** the list is [`LINES`](step2.py#L14), and the hero is [`first_hero`](step2.py#L27).
The heart of the box is one loop, a piece of code that runs again and again: [`while (z->state == 0)`](zm.c#L127).

**Try this:**

- 10,000 heroes like him (4 seconds on our computer):

  ```sh
  python3 step2.py 10000
  ```

  ```text
  10,000 heroes, 500 moves each
  best score: 15 of 350, reached by 1,197 of them
  treasures in the glass case, all together: 0
  heroes who died at least once: 5,939
  ```

- Can you get a hero past 15 points? He picks from what's in `LINES`, so give him better lines. In `step2.py`, put these
  two at the front of the list, and run 10,000 heroes again:

  ```python
  LINES = ["move rug", "open trap door", "north", "south", "east", "west", "up", "down",
  ```

  ```text
  10,000 heroes, 500 moves each
  best score: 40 of 350, reached by 60 of them
  ...
  ```

  There's a trap door under the rug, and Zork gives you 25 points for getting into the cellar.

**Is it still Zork in there?** You can check that, if you like. [Frotz](https://gitlab.com/DavidGriffith/frotz) is a
well-known program that plays Zork. Install it with `sudo apt install frotz` on Ubuntu, Debian and Mint, or
with `brew install frotz` on a Mac that has [Homebrew](https://brew.sh), a program that installs other programs.
We've tried this part on Linux, and on a Mac with a Frotz that we built ourselves. We haven't tried it on Windows.

```sh
python3 step2_frotz.py
```

```text
40 games, 20,672 moves, 985,418 letters
different: 0 of 40
...
```

You can skip this. No other step needs it.

### Step 3: his eyes

*In the video: 6:11. It takes a moment.*

```sh
python3 step3.py
```

```text
He's in the cellar, and his lamp is on.

Turn off the lamp. These drawers have changed:
[2, 37, 51, 61, 72, 80, 86, 103, 134, 149]

Again, on and off. Only one drawer goes 1, 0, 1, 0: number 51. That's the light.
...
And now one step in the dark. Look at 0 (the room), 1 (the score) and 102.

> south
  Oh, no! A lurking grue slithered into the room and devoured you! **** You h
  0: 33 to 87,  1: 40 to 30, ...  102: 0 to 1, ...
```

**What just happened?** Zork keeps notes for itself in 240 drawers, with a number in each. He does one thing, and we
look at which numbers have moved. That's how you find out that drawer 51 is the light, and that 102 counts how often he's died.

**Look at the code:** [`snap`](step3.py#L11) writes down all 240 numbers. The names we gave to the numbers are in
[`world.py`](world.py), and there's a [list further down](#the-numbers-we-know).

**Try this:** Write `show("jump")` at the very end of `step3.py`, and run it again. Which drawers move when he jumps?

### Step 4: the map

*In the video: 8:56. It takes a moment.*

```sh
python3 step4.py
```

```text
110 rooms. The first one has these doors:
...
Water, poured in front of the house:
  step 0: West of House
  step 1: North of House, Forest, South of House
...
  wet: 16 rooms
  West of House to Up a Tree: north, north, up
  West of House to Kitchen: no way

He walks round the house and opens the window. Water again:
...
  wet: 19 rooms
  Behind House to Living Room: west, west
...
```

**What just happened?** We pour water on the map where he stands, and it runs through every open door at once. The first
water that gets to a room took the shortest way. The kitchen stays dry at first, because its window is shut.

**Look at the code:** the water is [`path`](world.py#L89), and which doors count is decided in
[`ways_out`](world.py#L75).

**Try this:** Write `show_way(g, "TREASURE")` at the very end of `step4.py`. That's the thief's room, and at this point
there's `no way`, because the troll is standing in between. The names of all rooms you can ask for are in `R`, in `world.py`.

### Step 5: the plan

*In the video: 11:18. It takes a moment.*

```sh
python3 step5.py
```

```text
Game number 0
  surface     25 lines typed    15 points
  troll        9 lines typed    40 points
  maze        16 lines typed    55 points
  painting    10 lines typed    65 points
...
  finish       7 lines typed   350 points
19 of 19 treasures in the glass case, 350 of 350 points, 379 lines typed
How it ended: won
```

**What just happened?** He played a whole game of Zork and won it. The plan is a list of ten trips, and each trip is a
short piece of code. The visit to the thief and the walk to the end come on top. When a trip can't start yet, the next
one goes first.

**Look at the code:** the list is [`LEGS`](hero.py#L299), a short trip is [`leg_painting`](hero.py#L395), and
[`ready`](hero.py#L339) says which trips have to wait.

**Try this:** This hero knows nothing about danger yet, so he doesn't always win. Try other games:

```sh
python3 step5.py 3
```

```text
...
How it ended: killed by the troll
```

### Step 6: teach him not to die

*In the video: 13:20. It takes a moment.*

```sh
python3 step6.py
```

```text
...
> attack troll with sword Clang! Crash! The troll parries.
The flat of the troll's axe hits you delicately on the head, knocking you out.

>
> attack troll with sword Clang! Crash! The troll parries.
The troll neatly removes your head.
...
Game 1,227, rules: 0 of 6. How it ended: killed by the troll
```

That's game number 1,227 without any of our six safety rules. Now give him the first rule, then the second, and so on:

```sh
python3 step6.py 1
```

```text
...
Game 1,227, rules: 1 of 6. How it ended: lost: the lamp burned out
```

Or look at all seven at once:

```sh
python3 step6.py all
```

```text
Game 1,227
  rules: 0   killed by the troll   (30 points)
  rules: 1   lost: the lamp burned out   (40 points)
  rules: 2   killed by the thief (troll)   (30 points)
  rules: 3   eaten by a grue (mine)   (226 points)
  rules: 4   stuck: no way from Drafty Room to Shaft Room   (236 points)
  rules: 5   lost: the diamond is gone   (324 points)
  rules: 6   won   (350 points)
```

**What just happened?** Zork rolls dice for many things, for each blow in a fight, for example. Here, every game has a
number, and all its dice come from that number. So the same hero with the same number always dies the same death.
That's how you can watch him, write a rule, and see if it helps.
The word in parentheses is the trip he was on.

**Look at the code:** all six rules are in [`rules.py`](rules.py). It has fewer than 100 lines, and each rule is only a few of them.

**Try this:** Watch a whole game, move by move. The line in brackets comes first, but it shows where he is and how he's
doing *after* the move below it:

```sh
python3 step6.py 3 whole
```

```text
...
[Machine Room, strength 5, 236 points, dark]
> take diamond
   It's too dark to see!
[Entrance to Hades, strength 5, 226 points]
> north
   Oh, no! A lurking grue slithered into the room and devoured you! ...

Game 1,227, rules: 3 of 6. How it ended: eaten by a grue (mine)
```

For another game, say which one: `python3 step6.py 6 game 584`.

### Step 7: dice, copies, and many games

*In the video: 18:50 for the dice and the copies, 20:09 for the many games.*

```sh
python3 step7.py
```

```text
Two games with the number 7. The same words?
True
True
True
True

His whole game is one block of memory: 33,616 bytes.
He's in the mine, and the game has just said: The thief seems to have left you in the dark.
  10,000 copies type north: 7,930 of them are eaten
  10,000 copies type wait: 0 of them are eaten
```

**What just happened?** We copied one moment 10,000 times and changed only the dice in each copy. Walking on in the dark
wasn't bad luck. It was a bad idea.

Now let him play 2,000 games. On our computer, that takes 20 seconds. On a small one, it can take a few minutes,
and nothing moves on the screen while it runs:

```sh
python3 step7.py 2000
```

```text
[('won', 1976), ('killed by the thief (maze)', 9), ('lost: the lamp burned out', 7), ...
(20 seconds, one game after the other)

2,000 whole games in 1.8 seconds, 1,086 a second
   1,976  won                                                     for example game 0, 1, 2
       9  killed by the thief (maze)                              for example game 584, 591, 703
       7  lost: the lamp burned out                               for example game 97, 300, 1024
       2  killed by the thief (dam)                               for example game 545, 639
       2  lost: no light                                          for example game 760, 1773
       2  stuck: no way from Drafty Room to Shaft Room            for example game 1543, 1763
       1  killed by the thief (temple)                            for example game 677
       1  killed by the thief (mine)                              for example game 949
```

**What just happened?** He played the same 2,000 games twice: first one after the other, then on all the cores of your
computer at once. The games end the same way both times. Only the seconds will be different on yours. The first list has
the seven biggest piles, the second one has all of them. A pile is all the games that ended in the same way, and you see a
few numbers from each.

**Look at the code:** [`one_moment`](step7.py#L36) makes the copies, and [`two_thousand`](step7.py#L55) counts the endings.

**Try this:**

- Play them with only the first three rules, and you see which death the fourth rule is for:

  ```sh
  python3 step7.py 2000 3
  ```

  ```text
  2,000 whole games in 1.7 seconds, 1,149 a second
     1,916  won                                                     for example game 0, 1, 2
        51  eaten by a grue (mine)                                  for example game 75, 107, 153
  ...
  ```

- `python3 step7.py 300` is the short version, if 2,000 games take too long on your computer.
- `python3 step7.py 60000` plays 60,000 games, as in the video. That's a minute on our computer.

### Step 8: change one line of Zork

*In the video: 21:51. It takes 3 seconds on our computer.*

```sh
python3 step8.py
```

```text
three bytes, at place 67455: 0D 26 00 is now B4 B4 B4 (three times: do nothing)
60,000 fights each, sword against the thief:
  zork1.z3          with the egg  1,965 won =  3.3 in 100     without a present  1,555 won =  2.6 in 100
  zork1-changed.z3  with the egg 46,352 won = 77.3 in 100     without a present  1,555 won =  2.6 in 100
```

**What just happened?** The hero gives the thief a present and then attacks him. It doesn't help, because one line of
Zork makes the thief forget the present right away. So we made a second game file without that line and played the same
fights again. Your `zork1.z3` stays as it is. The new file is `zork1-changed.z3`.

**Look at the code:** [`take_the_line_out`](step8.py#L28) changes the three bytes, and [`fight`](step8.py#L62) is one fight.

**Try this:** `python3 step8.py 3000` is faster. With fewer fights, the result is a little less exact.

That's the whole video. From here on, it's your bench.

---

## 4. Make it your own

### Your first rule: the bat and the garlic

This is the puzzle from the video, at 20:09 and after. You need no experience for it. You change one line.

**1. Find a death.** This hero has all six rules, but he leaves his garlic at home:

```sh
python3 step7.py 2000 bat
```

```text
2,000 whole games in 1.4 seconds, 1,398 a second
   1,984  blown up by gas (mine)                                  for example game 0, 1, 2
...
```

**2. Watch one of them die.** Take a number from the pile:

```sh
python3 step6.py bat game 0
```

```text
...
[Coal Mine, strength 6, 280 points]
> north
   Bat Room ... A large vampire bat, hanging from the ceiling, swoops down at you! Fweep! Fweep! Fweep! The bat grabs you by the scruff of your neck and lifts you away.... Coal Mine ...
[Coal Mine, strength 6, 280 points]
> south
   Coal Mine This is a nondescript part of a coal mine.
[Entrance to Hades, strength 5, 270 points]
> north
   Gas Room This is a small room which smells strongly of coal gas. ... I would have thought twice about carrying flaming objects in here. ** BOOOOOOOOOOOM ** ...

Game 0, hero: bat. How it ended: blown up by gas (mine)
```

The bat drops him somewhere in the mine, he's carrying a burning torch, and his way out goes through a room full of gas.
But bats can't stand garlic.

**3. Write the line.** [Open `rules.py`](#how-to-change-a-file). Near the end, you find this:

```python
class Forgetful(Hero6):
    """The one for you: he forgets the garlic, and nobody has told him about fire and gas."""
    garlic_against_the_bat = False
    keeps_fire_from_gas = False

    def pack_for_the_mine(self):
        pass
```

(The answer is right below it. Try it without looking.) `pass` means: do nothing. Replace that one word, so that the
line looks like this, with eight spaces in front:

```python
        self.fetch("GARLIC")
```

Save the file.

**4. Run them all again:**

```sh
python3 step7.py 2000 bat
```

```text
2,000 whole games in 1.9 seconds, 1,068 a second
   1,976  won                                                     for example game 0, 1, 2
...
```

From nobody to 1,976. You've just done what we did all day: find a death, watch it, write a line, run them all again.

**If it goes wrong,** look at [the messages for changed code](#when-youve-changed-the-code). To get the old file back, take
it out of the ZIP again.

### A rule that isn't in the video

Now a rule 7. There's a file for your own hero, [`my_hero.py`](my_hero.py). He starts with all six rules:

```sh
python3 my_hero.py 2000
```

```text
 1,976  won                                              for example game 0 1 2
     9  killed by the thief (maze)                       for example game 584 591 703
     7  lost: the lamp burned out                        for example game 97 300 1024
...
```

**1. Watch a death.** Look at the line with the lamp. Seven heroes ended like that. Take game 97:

```sh
python3 my_hero.py watch 97
```

That's a long game. Scroll through its second half, and you see him wait in the living room, move after move, until he's
well again. The living room has its own light. But his lamp is burning all the time, and its battery runs down.

**2. Write the rule.** Rule 3 is the one that says how he rests. Take it from `rules.py`, and add one line. In `my_hero.py`,
the class `MyHero` is your hero. A class is a bundle of functions, and a function is a piece of code with a name. It starts
with `def`. Put this one into the class. That means: below the line in quotes under `class MyHero(Hero6):`, and above
`def ending(number):`. At the end of the file, it would do nothing.

```python
    def rest(self):
        g = self.g
        safe = nearest(g, lambda room: g.attr(room, A["ON"]))
        self.goto(safe)
        self.save_the_lamp()                # this line is new
        while self.wound() > 0:
            self.do("wait")
```

**3. Run them all again:**

```sh
python3 my_hero.py 2000
```

```text
 1,981  won                                              for example game 0 1 2
     8  killed by the thief (maze)                       for example game 584 591 703
     6  stuck: no way from Drafty Room to Shaft Room     for example game 153 634 851
     3  killed by the thief (temple)                     for example game 1368 1521 1649
     2  killed by the thief (dam)                        for example game 545 639
```

The lamp pile is gone. But look at `stuck: no way from Drafty Room to Shaft Room`. That was 2, and now it's 6. A new line
changes what happens afterwards, and that's why you run all the games again and not only the one you've fixed.

Is the rule good? Five more wins in 2,000 could be luck. So we ran 60,000: 59,496 wins instead of 59,348. It's good.

**The next death is yours.** Take the pile with the 6, and watch game 153. There's one more line in it, and it empties the
whole pile. If you want to find it, too: he's stuck because the passage is so narrow. Rule 5 in
`rules.py` is about that passage. Copy its function `after_each_step` into your class, below `rest`. Then let him type
`inventory` in there, watch game 153, and you see what else he's carrying. Let him drop one thing at a time, and run them all
again. The first guess may make it worse. That happened when we tested this guide, too.

From here on, you change only the class `MyHero`. If you write a function that already exists in `rules.py` or `hero.py`,
yours replaces the old one. So copy the old lines into it first, and then change them. Some handles that help:

| You want | You write |
|---|---|
| leave a fight earlier or later | `def must_leave(self, enemy):` and return `True` or `False` |
| do something after each move at the diamond machine (rules 4 and 5 are in there) | `def after_each_step(self):` |
| look at his strength, or how badly he's hurt | `self.hp()`, `self.wound()` |
| send him somewhere, take something, or put it down | `self.goto(R["GALLERY"])`, `self.fetch("ROPE")`, `self.drop("ROPE")` |
| type something into the game | `self.do("wait")` |
| see what he's carrying, when you watch the game | `self.do("inventory")` |
| know where he is, and what he has | `self.at() == R["CELLAR"]`, `self.inhand("LAMP")` |

All of them are in [`hero.py`](hero.py).

### Find out what a drawer means

In step 3, we did one thing and looked at what moved. You can also watch a whole game that way.
[`my_drawers.py`](my_drawers.py) plays one, and lists every drawer that goes from 0 to 1 exactly once and stays there.
Those are switches: something has happened in the game, and Zork remembers it.

```sh
python3 my_drawers.py
```

```text
How it ended: won
  10  ulysses                  The cyclops, hearing the name of his father's deadly nemesis
  13  take sceptre             Taken.
  14  wait                     Time passes...
  21  attack troll with sword  Your sword crashes down, knocking the troll into dreamland.
  47  open window              With great effort, you open the window far enough to allow e
...
 108  wave sceptre             Suddenly, the rainbow appears to become solid and, I venture
...
 126  move rug                 With a great effort, the rug is moved to one side of the roo
 141  light candles with match The candles are lit. The flames flicker wildly and appear to
```

So 47 is the window, 108 is the rainbow, and 126 is the rug. What's 14? He only waited. Look at the moves before it: he'd
opened the dam. Drawer 14 says that the lake is empty, and that's when a new way opens on the map.

**Go on from here:** At the very end of `my_drawers.py`, add `print(changes[77])`. It moves only once in this game, too,
but not from 0 to 1. What does it count? Then check your answer, because one change can be a coincidence. In game 1,227, the thief steals his
light, and he needs one more match than usual. So change `Hero6(0)` to `Hero6(1227)` in `my_drawers.py`, run it again, and see
if drawer 77 has moved once more.

### Change the plan

The plan is the list `LEGS`, and you can give your own hero another one. What happens if he fetches the painting last
instead of first? In `my_hero.py`, put this into the class `MyHero`, above `def rest`:

```python
    LEGS = ["surface", "troll", "maze",
            "temple", "rainbow", "dam",
            "hades", "boat", "mine", "painting"]
```

Keep the first three as they are. They always come first. Then run `python3 my_hero.py 2000`. With rule 7 from above still in
there, you see:

```text
 1,944  won                                              for example game 0 1 2
    41  killed by the thief (temple)                     for example game 63 68 166
     8  killed by the thief (maze)                       for example game 584 591 703
...
```

That's 37 heroes fewer. Why would a painting matter in the temple? It's worth 10 points, and every 70 points make him one
point stronger. Without the painting, he gets to 70 later. So he's still weak when he meets the thief in the temple.

Now let him go to the dam later, after the boat. The painting stays at the end:

```python
    LEGS = ["surface", "troll", "maze",
            "temple", "rainbow", "hades",
            "boat", "dam", "mine", "painting"]
```

Nobody gets home, and the pile tells you why:

```text
 1,951  stuck: no way from Living Room to Reservoir North for example game 0 1 2
...
```

The lake is still full. Some trips open the way for others.

**A trip of your own** is a name in the list, and a function with the same name and `leg_` in front. This one is silly, but
it works. After the painting, he goes home and jumps:

```python
    LEGS = ["surface", "troll", "maze",
            "painting", "applause", "temple", "rainbow",
            "dam", "hades", "boat", "mine"]

    def leg_applause(self):
        self.goto(R["LIVING"])
        self.do("jump")
```

```text
 1,979  won                                              for example game 0 1 2
...
```

### Ask Zork a question of your own

Step 8 is one way to ask Zork a question: change one thing, leave everything else alone, and play many times. You don't
have to change the game for that. In [`my_question.py`](my_question.py), we change only what he holds in his hand. Which
weapon is best against the thief?

```sh
python3 my_question.py
```

```text
10,000 fights with each weapon
  sword           247 won =  2.5 in 100
  nasty knife   6,971 won = 69.7 in 100
  axe             247 won =  2.5 in 100
```

So that's why our hero takes the knife to the thief. And the axe is exactly as good as the sword, down to the last fight.
For Zork, a weapon is a weapon, except for one: the thief is afraid of the knife.

These two lines make the difference:

```python
    zm.zm_move(there.block, O["SWORD"], 0)          # he puts his own sword away
    zm.zm_move(there.block, O[name], ME)            # and gets this weapon: the one thing that we change
```

The first one matters. In our first version, he kept his sword in his bag while he was testing the axe, and the axe came
out worse than it is. If you compare two things, make sure that only one of them is there. Everything else is the same for
all three: the moment, the dice, the thief.

**How to trust your answer:** The sword is a check. Step 8 plays the same fights, with a sword and without a present, and
`python3 step8.py 10000` counts 247 wins, too. If you build a test, let it answer a question first whose answer you know.

**More questions to start with:**

- What if he goes up there later, with more points? Points make him stronger.
- What if he's already hurt when he goes up?
- How often does the troll knock him out before he's done anything? Copy the moment in the cellar, and type `north`.

### Take another line out of Zork

This one goes deeper. In step 8, the thief wakes up because of one line, and that line stands in Zork's code more than
once. What if we take out the other one, too, the one that wakes him when you strike?

In [`step8.py`](step8.py#L33), find the line `game[AT:AT + 3] = bytes.fromhex("B4 B4 B4")`, and put this one below it:

```python
    game[66052:66055] = bytes.fromhex("B4 B4 B4")
```

Run `python3 step8.py 10000`. It still says "three bytes", because that text doesn't know about your change. The first
result is the old one, and then the box refuses:

```text
zork1-changed.z3 isn't the Zork that this box was made for. Move it away and type: python3 get_zork.py
```

That's on purpose. The box trusts what's in a game file, so it only takes files that it knows by their fingerprint.
A fingerprint is a long number that's worked out from a file. Change one byte, and it's a different number.
Get the one of your new file (this is one line, and on Windows it starts with `python`):

```sh
python3 -c "import hashlib; print(hashlib.sha256(open('zork1-changed.z3', 'rb').read()).hexdigest())"
```

```text
ded7f919096fe3da684991eb0ead50ebc031ad54dbbfa3f81d4bad2197391904
```

In `box.py`, add it to the line that starts with [`KNOWN`](box.py#L18), in quotes and with a comma:

```python
KNOWN = {SHA256, "07eb4a9cf85dfd4749b7422fe950c44e577044dafbd06c17e46799ee83233c10",
         "ded7f919096fe3da684991eb0ead50ebc031ad54dbbfa3f81d4bad2197391904"}
```

If you see another number than ours, don't add it. Then something else in the file is different, too. Get a fresh Zork and start
again. The box runs whatever is in a file that it trusts, so only add files that you made yourself. Now run it again:

```sh
python3 step8.py 10000
```

```text
...
  zork1-changed.z3  with the egg 10,000 won = 100.0 in 100     without a present    247 won =  2.5 in 100
```

He never wakes up any more, and our hero wins every single fight.

**To find other lines,** look into Zork's source,
[1actions.zil](https://github.com/historicalsource/zork1/blob/97b7b3d68c075dd9af7da499c3e9690ada3471fd/1actions.zil).
`<SETG NAME <>>` means: put a zero into the drawer NAME. In the game file, that's `0D`, then the drawer, then `00`.
The file counts its drawers from 16. So drawer 22 is number 38 there, and that's written `26` in hex, the way of counting
that programmers use for bytes.

---

## 5. How the pieces fit

```text
     your own hero             my_hero.py    your rules go here
         |                        |
         v                        v
     our rules                 rules.py      six rules that keep him alive
         |                        |
         v                        v
     the player                hero.py       his hands, his eyes, his plan
         |                        |
         v                        v
     names and the map         world.py      "LAMP" is 146, and the way home
         |                        |
         v                        v
     Python's side             box.py        push in a line, read the answer
         |                        |
         v                        v
     the box, in C             zm.c          pretends to be a Z-machine
         |                        |
         v                        v
     the game                  zork1.z3      Zork itself, as a file
```

Every file uses the ones below it. The steps are small programs on top that each show one layer.

| File | What it does |
|---|---|
| `get_zork.py` | fetches the game and checks that it's the right one |
| `build_box.py` | turns `zm.c` into something that Python can load |
| `zm.c` | the box: 249 lines of C that pretend to be a Z-machine |
| `box.py` | `Game`, one running game: `do(line)` types a line, `g(n)` reads a drawer, `parent(thing)` says what a thing is in, `copy_from(other)` copies a whole game |
| `world.py` | names for the numbers of things, rooms and drawers, and the map with `path` and `nearest` |
| `hero.py` | `Hero`, the player: walking, taking, fighting, the ten trips |
| `rules.py` | `Hero1` to `Hero6`, each with one rule more than the one before, and `play(number)` |
| `step1.py` to `step8.py` | the steps of the video |
| `my_hero.py`, `my_drawers.py`, `my_question.py` | for your own experiments, see [part 4](#4-make-it-your-own) |
| `step2_frotz.py` | compares our box with Frotz, if you have it |

### The numbers we know

The game file has no names for these. The first three drawers mean the same in every game for this kind of computer. The
others, you have to figure out, by watching them as in step 3, or by reading Zork's source. So read this list as "this is
what it seems to do". The ones that our hero uses have a name in `world.py`.

**Drawers**, read with `g.g(number)`:

| Drawer | What it says |
|---|---|
| 0 | the number of the room he's in |
| 1 | his score |
| 2 | the number of moves |
| 51 | 1 if he can see, 0 if it's dark |
| 102 | how often he's died |
| 14 | 1 when the lake behind the dam is empty |
| 111 | 1 when the ghosts are gone |
| 22 | 1 while the thief is admiring your present |
| 10 | 1 when the cyclops has run away |
| 21 | 1 when the troll no longer blocks the way |
| 47 | 1 when the kitchen window has been opened |
| 99 | 1 when the rope is tied to the railing |
| 107 | 1 when the way to the last room is open |
| 108 | 1 when the rainbow is solid |
| 126 | 1 when the rug has been moved |

**Marks** on a thing or a room, read with `g.attr(thing, number)`, 1 or 0:

| Mark | Name in `world.py` | What it says |
|---|---|---|
| 6 | `A["LAND"]` | a room on dry land |
| 7 | `A["HIDDEN"]` | you can't see it |
| 9 | `A["SACRED"]` | the thief leaves it alone |
| 11 | `A["OPEN"]` | it's open |
| 19 | `A["ON"]` | it gives light. For a room: it has its own light |

**Notes** on a thing, read with `g.prop(thing, number)`:

| Note | Name in `world.py` | What it says |
|---|---|---|
| 7 | `STRENGTH` | for the troll and the thief: how strong they are. For you: 0 when you're well, less when you're hurt |
| 15 | `SIZE` | how heavy it is |

The numbers of all things and rooms are in `O` and `R` in [`world.py`](world.py). You yourself are thing number 44, `ME`.

---

## 6. When something goes wrong

**Read the last line first.** Python often prints many lines that start with `Traceback`. That's only the way it took.
What went wrong is in the last line. Find it here.

### Typing and folders

| You see | Why | What to do |
|---|---|---|
| `zsh: command not found: python3` or `bash: python3: command not found` | Python isn't installed, or there's a typo | Check the spelling. Then install Python: [Mac](#mac), [Linux](#linux) |
| `Python was not found; run without arguments to install from the Microsoft Store...`, or the Microsoft Store opens | Windows has a placeholder with the name `python`, but no Python | Do point 3 under [Windows](#windows). If you've already done it: click Start, open "Manage app execution aliases", and switch the Python entries off and on again |
| `The term 'python' is not recognized...` or `'python' is not recognized as an internal or external command...` | Windows doesn't know where Python is | Close the terminal and open a new one. If that doesn't help, do point 3 under [Windows](#windows) again |
| `can't open file '...step1.py': [Errno 2] No such file or directory` | You're in the wrong folder, or there's a typo in the name | Type `ls` (Windows: `dir`). If you don't see `step1.py`, go into the right folder, see point 6 for [Windows](#windows) or point 5 for the [Mac](#mac) |
| `cd: no such file or directory: ...` or `cd: ...: No such file or directory` | The folder has a different name or is somewhere else | From the ZIP, it's called `zork-step-by-step-main`. On a Mac, drag it into the window instead of typing its name |
| `command not found: step1.py` | You left out `python3` | `python3 step1.py` |
| `command not found: python3step1.py` | The space is missing | `python3 step1.py` |
| `permission denied: ./step1.py` | Same thing. These files don't start by themselves | `python3 step1.py` |
| On Windows, you double-clicked the ZIP, and nothing runs in there | The files are still packed | Right-click the ZIP and choose **Extract All...**, then use the new folder |
| `Operation not permitted` on a Mac | The terminal isn't allowed to look into Downloads | System Settings, Privacy & Security, Files and Folders: allow it for Terminal. Or move the folder to your home folder |

### Python itself

| You see | Why | What to do |
|---|---|---|
| `(86838, '\x03')` in step 1, or `SyntaxError: invalid syntax` in `get_zork.py`, which you haven't changed | That was Python 2, from many years ago | Type `python3` instead of `python`. On Windows, install a new Python |
| `TypeError: __init__() got an unexpected keyword argument 'capture_output'` | Your Python is too old, 3.6 or older | Install a newer one. You need 3.9 |
| `This is a 32-bit Python, and the box needs a 64-bit one. ...` | That's a Python for older computers | Install the 64-bit Python, then build the box again |

To see which Python you have:

```sh
python3 -c "import sys; print(sys.version.split()[0], '64-bit' if sys.maxsize > 2**32 else '32-bit')"
```

### Getting the game

| You see | Why | What to do |
|---|---|---|
| `The game isn't here yet. Type: python3 get_zork.py` | You skipped a line | Type exactly that |
| `FileNotFoundError: [Errno 2] No such file or directory: 'zork1.z3'` in step 1 | The game isn't in this folder | `python3 get_zork.py`. If you've done that, you're in another folder |
| `The game could not be fetched (...)` | No internet, or something blocks it | Do the four points that the script prints. You download one file with your browser |
| `The game could not be fetched (what came isn't the right file: ...)` | Something in between sent another file, a login page, for example | Do the four points, or try another network |
| `There is a zork1.z3 here, but it isn't the right one (...)` | A broken download, or another version of Zork | Move `zork1.z3` out of this folder, and type `python3 get_zork.py` |
| `zork1.z3 isn't the Zork that this box was made for. ...` | The same. All the numbers here belong to one exact version | The same |
| `zork1.z3 isn't a game that this box can play.` | The box couldn't open the file. We've never seen this one | Move the folder to a place with a short and simple name. If it stays, [tell us](#7-still-stuck) |

### Building the box

| You see | Why | What to do |
|---|---|---|
| `The box isn't built yet. Type: python3 build_box.py` | You skipped a line | Type exactly that |
| Nothing moves after `Building the box with ziglang.` | It's working. On our two tests, it took 95 and 139 seconds | Wait up to five minutes. You need to do this only once |
| `No C compiler worked here. ...` | There's no compiler, or it isn't complete | Do what it says for your system. On Windows, that's `python -m pip install ziglang` |
| `No module named ziglang`, although you've installed it | There are two Pythons on your computer, and ziglang is in the other one | Use the same word for both lines: `python -m pip install ziglang`, then `python build_box.py` |
| `xcrun: error: ...` on a Mac | Apple's tools are missing or were lost in an update | `xcode-select --install` |
| `error: externally-managed-environment` | Your Python doesn't want extra packages. That's normal on Linux, and with Homebrew | You don't need ziglang there. Use `sudo apt install gcc` or `xcode-select --install` |
| `No module named pip` | Your Python came without pip, the program that installs packages | On Linux, you don't need it: `sudo apt install gcc` |
| `PermissionError: [Errno 13] Permission denied: ...` | You're not allowed to write in this folder | Move the folder to a place that belongs to you, like your home folder or Documents |
| `OSError: ...` with `libzm` or `zm.dll` in the line, and words like `invalid ELF header`, `file too short`, `incompatible architecture` or `not a valid Win32 application` | The box was built on another computer, by another kind of Python, or not to the end | Delete `libzm.dylib`, `libzm.so` or `zm.dll`, whichever is there, and type `python3 build_box.py` |
| On Windows, `zm.dll` disappears, or access to it is denied | An antivirus program may be holding it. It doesn't know the file, because it was made on your computer a moment ago | First close other terminals that still run a step, and build again. If it's the antivirus program, read what it says about the file. `zm.dll` is made from [`zm.c`](zm.c), and you can read all of that. If you aren't sure, leave it blocked, and [tell us](#7-still-stuck) which program it was and what it said |

### Running the steps

| You see | Why | What to do |
|---|---|---|
| Nothing moves in `step7.py 2000` | It prints only at the end | Wait, or stop it with Ctrl+C and try `python3 step7.py 300` |
| A long text that ends with `KeyboardInterrupt` | You pressed Ctrl+C | Nothing. That's how Python says goodbye |
| `After step6.py comes a number from 0 to 6, or one of these words: all, bat, garlic` | It doesn't know that hero | For example `python3 step6.py 3` |
| `After the word game comes a number, ...` or `The second word can be: whole, or game and a number, ...` in `step6.py` | A number is missing, or there's a typo | For example `python3 step6.py bat game 0` |
| `IndexError: list index out of range` in `step7.py` | There are only the rules 0 to 6 | `python3 step7.py 2000 6` |
| `IndexError: list index out of range` in `step2.py` | The number is missing after `hero` | `python3 step2.py hero 4711` |
| `ValueError: invalid literal for int() with base 10: '4,711'` | A number with a comma, or a word where a number belongs | Type the number without a comma: `4711` |
| `ModuleNotFoundError: No module named 'box'` | You have only one of the files | Get the whole folder. The files need each other |
| `There is no dfrotz on this computer. ...` | Frotz isn't installed | Install it, or skip `step2_frotz.py`. Nothing else needs it |
| `subprocess.TimeoutExpired: ...` in `step2_frotz.py` | Frotz took longer than five minutes for one game | Try it with fewer games: `python3 step2_frotz.py 10` |
| `The line isn't where it should be. ...` in step 8 | The game file it started from was already changed | Move `zork1.z3` and `zork1-changed.z3` out of this folder, and type `python3 get_zork.py` |
| `RuntimeError: the box stopped: ...` | The box met something that it doesn't know. We've never seen it with this Zork | Please [tell us](#7-still-stuck) |
| Your numbers are different from ours | You've changed a file, maybe without meaning to | Get a fresh copy of the folder, and compare. If they still differ, [tell us](#7-still-stuck) |

### When you've changed the code

| You see | Why | What to do |
|---|---|---|
| `SyntaxError: invalid character '“' (U+201C)` | The editor made curly quotes out of straight ones | Type the quotes again, as `"`. On a Mac, turn off Smart Quotes in TextEdit: Edit, Substitutions |
| `SyntaxError: invalid syntax`, or `'(' was never closed` | A closing parenthesis, a quote or a colon is missing | Look at the line it shows, and then at the lines above, up to the last one that you've changed. Older Pythons notice it only a few lines further down |
| `IndentationError: expected an indented block ...` | The spaces in front of the line are missing | Put the line exactly below its neighbors, usually eight spaces in |
| `IndentationError: unexpected indent` | There are too many spaces in front of the line | The same |
| `TabError: inconsistent use of tabs and spaces in indentation` | There's a tab in front of the line | Delete it, and type spaces |
| `NameError: name 'GARLIC' is not defined` | The quotes are missing | `"GARLIC"` |
| `NameError: name 'fetch' is not defined`, or `'do'`, `'goto'` and so on | `self.` is missing in front | `self.fetch("GARLIC")` |
| No error, but the numbers are the same as before | The file isn't saved. Or the name after `def` has a typo. Or your function isn't inside the class | Save it, compare the name letter by letter with the one in `rules.py`, and check that it stands above `def ending`, four spaces in |
| `AttributeError: 'MyHero' object has no attribute 'leg_applause'` | There's a name in `LEGS`, but no function with that name and `leg_` in front | Write the function, or fix the typo |
| `KeyError: 'garlic'` | The names in `world.py` are written in capital letters | `"GARLIC"` |
| `no clean game found` in step 8 | With your change in `hero.py` or `rules.py`, no hero gets to the thief unhurt | Put your rules into `my_hero.py`, and leave those two as they were |
| `... isn't the Zork that this box was made for` for a file that you made | The box takes only files that it knows | [Take another line out of Zork](#take-another-line-out-of-zork) shows how to add yours |

---

## 7. Still stuck?

[Open an issue on GitHub](https://github.com/stillrunsfine/zork-step-by-step/issues/new). An issue is a message that
everybody can read, so other people may find your answer there, too. You need a free GitHub account for it. Put this into it:

1. **Your computer:** Windows, Mac or Linux, and which version.
2. **Your Python:** what `python3 --version` says (Windows: `python --version`).
3. **What you typed,** the whole line.
4. **What you saw,** all of it, also the long part. Copy it as text, not as a picture. If your name is in there, for
   example in `C:\Users\...`, you can take it out.
5. **What you've changed,** if you've changed something.

If a sentence in this guide didn't help you, that's worth an issue, too.

And when it works, tell us in the comments of the video: **How many points did your random hero get?** Our best one had 15.
If you've written a rule of your own, tell us which death it's for, and how many of 2,000 heroes come home with it.
