import turtle

#Variable assigning turtle to t.
t=turtle.Turtle()

#Variable for loop
run = 1

#For loop that continues 5 times to complete a star.
for run in range(5):
    #Directions the turtle goes to.
    t.forward(100)
    t.left(72)
    #Goes ri
    t.forward(100)
    t.right(144)
    