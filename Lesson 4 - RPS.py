#Name: Cyberlit Silva
#Program Name: RPS
#Date Completed: March , 2024
#Desc: Play RPS with the computer :)

print ("Let's play RPS! Choose between 'rock', 'paper', or 'scissors'.")
print (" ")
you = input("Rock, paper, scissors... Shoot! ")
computer = "rock" or "scissors" or "paper"
print ("The computer chose {}" .format(computer)+".")

print (" ")

if you == "rock" and computer == "scissors":
    print("You win!")
if you == "paper" and computer == "rock":
    print("You win!")
if you == "scissors" and computer == "paper":
    print("You win!")
if you == "paper" and computer == "scissors":
    print("The computer wins!")
if you == "rock" and computer == "paper":
    print("The computer wins!")
if you == "scissors" and computer == "rock":
    print("The computer wins!")
if you == "rock" and computer == "rock":
    print("Tie!")
if you == "scissors" and computer == "scissors":
    print("Tie!")
if you == "paper" and computer == "paper":
    print("Tie!")