#Prog: Square Wave
#Name: Cyberlit Silva
#Date: June 4, 2024
#Desc: Making a wave in the cartesian plane.

import turtle
#Turtle is assigned to a variable.
t = turtle.Turtle()

#Variable for loop
run = 1

#Directions for cartesian plane.
t.forward(300)
#Cartesian plane coordinates for the middle.
t.goto(0, 0)
t.left(90)
t.forward(100)
t.goto(0, 0)
#Color of turtle turns red.
t.color("red")

#Loop that continues 3 times.
for run in range(3):
    t.forward(50)
    t.right(90)
    t.forward(50)
    t.right(90)
    t.forward(100)
    #Second loop that occurs twice in each loop of the first one. (So i don't need to type the same code twice.)
    for run in range(2):
        t.left(90)
        t.forward(50)
    