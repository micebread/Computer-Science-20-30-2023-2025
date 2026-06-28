#Prog: Turtle - Circles1
#Name: Cyberlit Silva
#Date: June 4, 2024
#Desc: Make a row of circles


import turtle
#Variable for the name of the turtle.
t=turtle.Turtle()
#Variable for loop
run = 1

#User input for the amount of circles the user wants, changed into an integer.
userinput = int(input("How many circles do you want?: "))


#For loop that continues the amount of times the number the user inputted.
for run in range(userinput):
    t.circle(25)
    #Since the circle goes around fully (360 degrees), making it go forward just makes the next cirle to the right.
    t.forward(10)