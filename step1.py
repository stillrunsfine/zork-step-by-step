"""Step 1. The whole game is one file. You type: python3 step1.py"""
game = open("zork1.z3", "rb").read()
print(len(game), game[0])
