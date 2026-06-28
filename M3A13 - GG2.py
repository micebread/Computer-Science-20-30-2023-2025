# ANONUN SENSE ANUNON SEI
# Name: Cyberlit Silva
# Program Name: GG
# Date Completed: March , 2024
# Desc:

import random
Numbr = random.randint(1, 2)
Run = "Y" or "N"
Guess = input("Enter a number betwen 1-10.  Answer: " )
Guess =int(Guess)
print ("The number was {}" .format(Numbr))

print(" ")
if Run == "Y":
    if (Guess == Numbr):
        print ("Good job, that was the right answer!")
    else:
        print ("Nice try!")

Run = (input("Do you want to try again? Enter 'Y' or 'N': "))