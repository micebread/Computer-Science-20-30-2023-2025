#Prog: Turtle - Circles1
#Name: Cyberlit Silva
#Date: May 31, 2024
#Desc: Make a row of circles

#Variable for loop
run = 1

import turtle
#Variable assigning turtle to t.
t=turtle.Turtle()

t.circle(72)
t.penup()
t.goto(-7,95)
t.pendown()

#For loop that continues 12 times
for run in range(13):
    #Circle radius: 35 pixels
    t.circle(25)
    #After completing the circle, turtle goes forward and turns a little to the
    t.forward(12)
    t.right(30)