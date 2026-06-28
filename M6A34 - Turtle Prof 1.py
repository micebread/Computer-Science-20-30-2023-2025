#Prog: Turtle Proficiency
#Name: Cyberlit Silva
#Date: June , 2024
#Desc:

import turtle
t = turtle.Turtle()
print("Let's customize your character! (Based off of Fuuko from Undead Unluck.")
run = input("Press enter to continue. ")
print(" ")

if run == "":
#     bg color
#     t.s.bgcolor(0.702, 0.89, 1)
    print("Let's draw the head.")
    t.color(0.902, 0.8, 0.698)
    t.begin_fill()
    t.penup()
    t.goto(-150, 100)
    t.pendown()
    t.goto(-150, 0)
    t.right(45)
    t.fd(20)
    for loop in range(5):
        t.fd(30)
        t.left(5)
    t.left(40)
    for loop in range(5):
        t.left(5)
        t.fd(30)
    t.fd(20)
    t.left(45)
    t.fd(100)
    for loop in range(11):
        t.left(15)
        t.forward(36)
    t.goto(-150, 100)
    t.end_fill()

#Hair
hair_input = input("What color would you want her hair to be?\n y=yellow, br=brown, bl=black, w=white, r=red: ")
if hair_input == "bl":
    t.color(0.29, 0.298, 0.388)
elif hair_input == "w":
    t.color(0.965, 0.969, 0.98)
elif hair_input == "r":
    t.color(0.831, 0.408, 0.29)
elif hair_input == "br":
    t.color(0.478, 0.396, 0.337)
elif hair_input == "y":
    t.color(0.969, 0.929, 0.831)
else:
    print("\nInvalid color! (Reset program)")
    run = "loop_end"

if run == "":
    t.begin_fill()
    t.left(130)
    for loop in range(4):
        t.left(5)
        t.fd(30)
    t.right(140)
    for loop in range(5):
        t.left(5)
        t.fd(30)

    t.left(150)
    t.fd(66)
    t.right(140)
    t.fd(33)
    t.left(150)
    for loop in range(4):
        t.right(5)
        t.fd(30)

    t.right(140)
    for loop in range(5):
        t.left(8)
        t.fd(29)
    t.right(60)
    t.fd(160)
    t.left(145)
    for loop in range(4):
        t.left(6.5)
        t.fd(28)

    t.right(150)
    t.fd(40)
    t.left(145)
    t.fd(50)
    for loop in range(26):
        t.left(8)
        t.fd(28)
    t.fd(40)
    t.left(145)
    t.fd(40)
    t.right(155)
    for loop in range(4):
        t.left(6.5)
        t.fd(23)
    t.left(150)
    t.fd(189)
    t.end_fill()

    #Face
    t.color(0.29, 0.298, 0.388)
    t.penup()
    t.goto(-55, -30)
    t.right(120)
    t.pendown()
    for loop in range(3):
        t.left(15.5)
        t.fd(27.5)
    t.penup()
    t.goto(-130, 50)