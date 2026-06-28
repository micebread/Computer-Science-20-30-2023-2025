#Prog: Turtle - Circles1
#Name: Cyberlit Silva
#Date: June 4, 2024
#Desc: Make a row of circles

#Variable for loop
run = 1

import turtle
#Variable assigning turtle to t.
t=turtle.Turtle()

#Directions for the outer circle
t.circle(72)
t.penup()
#Turtle goes in the middle of the top of the circle to print the smaller circles.
t.goto(-7,95)
t.pendown()

#For loop that continues 12 times
for run in range(13):
    #Makes the circles' radi to 25 pixels (half point of the circle so the diameter is 50 pixels)
    t.circle(25)
    #After completing the circle, turtle continues forward and turns right to draw the next circle slightly to the bottom right.
    t.forward(12)
    t.right(30)