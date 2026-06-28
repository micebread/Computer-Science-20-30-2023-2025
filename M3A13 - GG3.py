# Name: Cyberlit Silva
# Program Name: Guessing Game
# Date Completed: March 28, 2024
# Desc: Guess what number the computer is thinking of.

import random
Run = input("Hello! Do you want to guess the number I am thinking of? 'Yes' or 'No': ")
# Loop for user input to continue another round.
while Run == "Yes":
    Numbr = random.randint(1, 10)
    print (" ")
    Guess = input("Enter a number betwen 1-10.  Answer: " )
    Guess =int(Guess)
    print ("The number was {}" .format(Numbr))
# Random integer so that the number is different for every new loop/round.

    print(" ")
    if (Guess == Numbr):
        print ("Good job, that was the right answer!")
    else:
        print ("You were wrong, nice try!")
    Run = input("Do you want to try again? 'Yes' or 'No': ")
    
if Run == "No":
    print ("Oh. Ok. :(")
#End of the loop.