#Name: Cyberlit Silva
#Program Name: RPS
#Date Completed: March , 2024
#Desc: Play RPS with the computer :)

import random
print ("Let's play RPS! Choose between 'rock', 'paper', or 'scissors'.")
print (" ")
you = input("Rock, paper, scissors... Shoot! ")
computer = random.randint (1, 3)
if computer == 1:
    computer = "rock"
if computer == 2:
    computer = "paper"
if computer == 3:
    computer = "scissors"
print ("The computer chose {}" .format(computer)+".")

print (" ")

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
