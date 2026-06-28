#Name: Cyberlit Silva
#Program Name: RPS
#Date Completed: April 16, 2024
#Desc: Play RPS with the computer

import random
print ("Let's play RPS! Choose between 'rock', 'paper', or 'scissors'. (Only lowercase letters)")
print (" ")
you = input("Rock, paper, scissors... Shoot! ")
computer = random.randint (1, 3)
# I had to use the random integer code from the next lesson.
# A number from a range of 1 to 3 is randomly chosen, allowing the computers option to be different everytime.

#Conditionals for each option assigned to the random integer.
if computer == 1:
    computer = "rock"
if computer == 2:
    computer = "paper"
if computer == 3:
    computer = "scissors"
print ("The computer chose {}" .format(computer)+".")

print (" ")

#Conditionals for the results of the users input and computers option.
if you == "rock" and computer == "scissors":
    print("You win!")
elif you == "paper" and computer == "rock":
    print("You win!")
elif you == "scissors" and computer == "paper":
    print("You win!")
elif you == "paper" and computer == "scissors":
    print("The computer wins!")
elif you == "rock" and computer == "paper":
    print("The computer wins!")
elif you == "scissors" and computer == "rock":
    print("The computer wins!")
else: 
    print("Tie!")
#Comditional for the input and computers option being the same.
