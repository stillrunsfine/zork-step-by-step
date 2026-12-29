# How to make a program play Zork, step by step

The folder of the video ["How to Make a Bot That Plays a Game: Zork, Step by Step"](https://youtu.be/Eu44hChSXgA).
After every step, something works on your own computer.

New to this, or stuck? [GUIDE.md](GUIDE.md) takes you through everything, one small step at a time.

**You need** Python 3.9 or newer, and from step 2 on a C compiler. Nothing else gets installed.
Open a terminal in this folder. On Windows, type `python` wherever it says `python3` here.

**What was tested:** Windows, Mac and Linux, with Python 3.9 to 3.15. Your computer has to be a 64-bit one.
On Windows, it was tested on GitHub's test machines, not yet on somebody's own computer at home.
There, `python -m pip install ziglang` brings the C compiler, and `build_box.py` finds it by itself. The first build
with it takes two or three minutes, and nothing moves on the screen. That's normal.

## First: get the game

    python3 get_zork.py

You see: `zork1.z3 is here: 86,838 bytes.` It comes from the repository in which Zork became open source,
github.com/historicalsource/zork1. If your computer can't fetch it, the script tells you how to do it by hand.

## Step 1: the file

    python3 step1.py

You see: `86838 3`. That's the whole game, and the 3 says which kind of computer it was written for.

## Step 2: the box

    python3 build_box.py
    python3 step2.py
    python3 step2.py 10000

The first line turns `zm.c`, 249 lines of C, into a program that pretends to be a Z-machine. That's the made-up computer
that this Zork was written for, and such a program is called an interpreter. `box.py` loads it, and there it's called `Game`.
Then you see "West of House", the first conversation, and a hero who types 500 things without looking.
He gets a number. `python3 step2.py hero 4711` brings hero number 4711 back, word for word.
With 10,000 of them, the best one gets 15 points out of 350, and none of them brings home a treasure.

Is it still Zork? If you have Frotz (`brew install frotz` or `sudo apt install frotz`):

    python3 step2_frotz.py

You see: `different: 0 of 40`. With 5,000 games, that's 111 million letters, and still 0.

## Step 3: his eyes

    python3 step3.py

You see which of the 240 drawers change when he does something. Number 51 is the light, 0 is the room,
1 is the score, and 102 counts how often he's died: he dies twice here, and it goes to 1, and then to 2. The names we gave to all of them are in `world.py`.

## Step 4: the map

    python3 step4.py

You see the water run through the map. At first it gets into 16 rooms, and not into the kitchen,
because the window is shut. After "open window" there's a way.

## Step 5: the plan

    python3 step5.py

You see a whole game in ten trips, with the visit to the thief in between: 350 of 350 points. The plan is in `hero.py`.

## Step 6: teach him not to die

    python3 step6.py
    python3 step6.py 1

A game ends with his first death here, although Zork would wake him up again.
Game number 1,227, first without any of our six rules: the troll kills him. Then with the first rule, and so on, up to 6.
With six rules he wins. The rules are in `rules.py`. `python3 step6.py all` shows all seven at once,
and `python3 step6.py 3 whole` prints every move of the game with three rules.

## Step 7: dice, copies, and many games

    python3 step7.py
    python3 step7.py 2000

You see that the same number is always the same game, and what becomes of 10,000 copies of one moment.
Then he plays 2,000 games twice, first one after the other and then on all the cores of your computer at once,
and you see how they end, the biggest pile first, with a few game numbers from each pile.
Take one that he lost, and watch it: `python3 step6.py 6 game 584`. Then write a line.

- `python3 step7.py 2000 3` plays with only the first three rules.
- `python3 step7.py 2000 bat` is the one for you: this hero gets blown up. Watch him with
  `python3 step6.py bat game 0`. The line he needs is at the end of `rules.py`.
- `python3 step7.py 60000` plays 60,000 games. How long that takes depends on your computer.

## Step 8: change one line of Zork

    python3 step8.py

You see 60,000 fights with the thief, each time with a present for him: in Zork as it is, and in a Zork with one line taken out.
He wins 3 in 100, and then 77. The same fights without a present are next to it, so that's 240,000 fights in all. Your `zork1.z3` stays as it is. The changed game is a new file, `zork1-changed.z3`.

## What's in here

| File | What it does |
|---|---|
| `zm.c`, `box.py` | the box with the slot, and Python's side of it |
| `world.py` | names for the numbers, and the map |
| `hero.py` | hands, eyes, walking, the plan |
| `rules.py` | the six rules that keep him alive, and `play(number)` |
| `my_hero.py`, `my_drawers.py`, `my_question.py` | for your own rules and questions, see [GUIDE.md](GUIDE.md#4-make-it-your-own) |

The same number gives the same game on every computer, so you should see exactly the numbers above.
Only the seconds are your own.

He knows the map, the puzzles, how he feels and where his things are, even while the thief carries them. He never sees the dice, and he never sees a thief
that you wouldn't see. Nobody trains him, and he doesn't learn.

## What you may do with it

Our own code is under the MIT licence (`LICENSE`): use it, change it, build your own hero with it. Just keep the notice.
Most of it was written by AI programs and checked by others. A person asked the questions.

## What belongs to others

- **Zork I** is by Infocom. The game file and its source were released under the MIT licence by Microsoft in 2025.
  The licence is in `ZORK-LICENSE.txt`, and it also covers the two lines of Zork's source that are quoted in `step8.py`.
  Zork is a trademark of its owner. This folder has nothing to do with Microsoft, Activision or Infocom.
- **The dice** in `zm.c` use xoshiro256** and splitmix64 by David Blackman and Sebastiano Vigna, who gave them to the public domain.
- **Frotz** isn't in this folder. `step2_frotz.py` runs the one that you installed yourself.
- The line in step 8 was found by squam in the forum intfiction.org, in November 2025.
