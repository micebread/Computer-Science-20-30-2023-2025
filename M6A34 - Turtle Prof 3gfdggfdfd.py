#Prog: Turtle Proficiency
#Name: Cyberlit Silva
#Date: June , 2024
#Desc:

import turtle
t = turtle.Turtle()
t.speed(0)
ts = turtle.getscreen()
ts.bgcolor(0.588, 0.761, 1)
print("Let's customize your character! (Based off of Fuuko from Undead Unluck.")
run = input("Press enter to continue. ")
print(" ")

if run == "":
    print("Let's draw the head.")
    t.color(0.29, 0.298, 0.388)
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
    t.color(0.902, 0.8, 0.698)
    t.end_fill()

#Hair
hair_input = input("What color would you want her hair to be?\n y=yellow, br=brown, bl=black, w=white, r=red: ")
if run == "":
    t.color(0.29, 0.298, 0.388)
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
    t.goto(-130, 70)
    t.left(30)
    t.pendown()
    t.color("white")
    t.begin_fill()
    for loop in range(8):
        t.right(15)
        t.fd(14)
    t.right(35)
    for loop in range(16):
        t.right(10)
        t.fd(9)
    t.end_fill()
    t.color(0.29, 0.298, 0.388)
    t.penup()
    t.goto
    t.goto(-140, 63)
    t.left(30)
    t.pendown()
    t.right(65)
    for loop in range(8):
        t.right(14)
        t.fd(14)
    
    t.penup()
    t.goto(15, 60)
    t.left(120)
    t.pendown()
    t.begin_fill()
    for loop in range(8):
        t.right(14)
        t.fd(14)
    t.color("white")
    t.right(45)
    t.fd(13)
    for loop in range(10):
        t.right(15)
        t.fd(14)
    t.end_fill()
    t.penup()
    eye_input = input("\nWhat color do you want your eyes? (bl=black,br=brown, y=yellow, bu=blue, g=green): ")
    t.begin_fill()
    if eye_input == "bl":
        t.color = t.color(0.29, 0.298, 0.388)
    elif eye_input == "g":
        t.color(0.608, 0.769, 0.478)
    elif eye_input == "y":
        t.color(0.941, 0.886, 0.6)
    elif eye_input == "br":
        t.color(0.478, 0.396, 0.337)
    elif eye_input == "bu":
        t.color(0.439, 0.569, 0.871)
    t.goto(-62, 57)
    t.pendown()
    t.circle(30)
    t.end_fill()
    t.penup()
    t.begin_fill()
    t.goto(83, 59)
    t.pendown()
    t.circle(30)
    t.end_fill()
    t.penup()
    t.color(0.29, 0.298, 0.388)
    t.goto(-130, 100)
    t.right(82)
    t.pendown()
    for loop in range(5):
        t.right(11)
        t.fd(14)
    t.penup()
    
#     for loop in range(8):
#         t.right(14)
#         t.fd(14)
#     t.penup()
#     t.color(0.29, 0.298, 0.388)
#     t.goto(-130, 65)
#     t.pendown()
#     for loop in range(5):
#         t.right(15)
#         t.fd(17)