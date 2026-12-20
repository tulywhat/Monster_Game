'''
Created on Dec 10, 2026

@author: genesisduran
'''
#monster game where you have to guess where there is a monster
import time
from pickle import TRUE

def spookythinking():
    print(". ", end="", flush=True)
    for _ in range(3):
        time.sleep(2)
        print(" . ", end="", flush=True)
    print("\n")
print("You are being followed by monsters. You need to escape to get out of this house.\n")
spookythinking()
print("You only have 10 turns to be able to leave, if you use all your moves you cannot escape.\n")
spookythinking()
print("You need a weapon and a key to get out of this room.\n")
spookythinking()
print("You see a key.\n")
direction = input("Which direction do you move? Write L for left, R for right, F for forward, and B for backward:\n")
while direction != 'B' and direction != 'L' and direction != 'R' and direction != 'F':
        direction = input("")
print("You picked to move: " , direction)

directions_arr = [70,76,70,66,76,82,76,70,70,76]
monsters =       [82,66,76,82,70,66,82,76,82,70]
# B == 66
# 70 == F
# 76 == L
# 82 == R
escape = False
i = 0
correct_turns = 0
while i != 10:
    spookythinking()
    convertdir = ord(direction)
    print("I: ", i)
    while direction != 'B' and direction != 'L' and direction != 'R' and direction != 'F':
        direction = input("")
    if convertdir == directions_arr[i]:
        i += 1
        correct_turns += 1
        if correct_turns == 1:
            print("You got the item needed.")
            print("You see a sword.")
        elif correct_turns == 3:
            print("You got the sword! Time to get out.")
        elif correct_turns == 5:
            print("You escaped!")
            escape = True
            break
        else:
            print("There was no monster here.")
        direction = input("Which direction do you move now?\n")
        continue
    elif convertdir == monsters[i]:
        print("A monster got you! Game over...")
        break
    else:
        i += 1
        print("You hit a wall.")
        direction = input("Which direction do you move now?\n")
        continue
if i == 10:
    print("You were ambushed by monsters. You were not able to make it to the exit....")
    print("GAME OVER")
if escape == True:
    print("You were able to open the door before any monsters got you. You have escaped the spooky mansion...")