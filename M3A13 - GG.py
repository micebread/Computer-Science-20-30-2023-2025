# Name: Cyberlit Silva
# Program Name: Guessing Game
# Date Completed: March 28, 2024
# Desc: Guess what number the computer is thinking of!

import random
Run = input("Hallo! Do you want to guess the number I am thinking of? 'Yes' or 'No': ")
# Code below loops when user inputs Yes to when asked to play again. Random integer is also in there so the integer changes every loop.
while Run == "Yes":
    Numbr = random.randint(1, 10)
    print (" ")
    Guess = input("Enter a number betwen 1-10.  Answer: " )
    Guess =int(Guess)
    print ("The number was {}" .format(Numbr))

    print(" ")
    if (Guess == Numbr):
        print ("Good job, that was the right answer!")
    else:
        print ("You were wrong, nice try!")
    Run = input("Do you want to try again? 'Yes' or 'No': ")
    
if Run == "No":
    print ("Oh. Ok. :(")
    

    
    
# anonun sense anunon sei  !!!
# delete that later.