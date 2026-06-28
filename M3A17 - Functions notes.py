#Prog: Functions
#Name: Cyberlit Silva
#Date: April , 2024
#Desc: 

#Note: to add on a value, type valure += # (ex. score += 1)

import random
Topping = random.randint(1, 6)
if Topping == 1:
    Topping = "Cheese"
if Topping == 2:
    Topping = "Pepperoni"
if Topping == 3:
    Topping = "Sausage"
if Topping == 4:
    Topping = "Pineapple"
if Topping == 5:
    Topping = "Mushroom"

# money = 0

print ("Welcome to the pizzeria! You'll be working as our cashier and cook!")
print ("*You go to the counter and prepare for orders. A customer approaches.*")
print (" ")
print ("Customer: 'Hello, can I get a {} pizza?'" .format(Topping))

#Function 1
def make_order():
    print ("d")
# print ("You got $3")
# money += 3
# print (f"You currently have ${money}.")
#     print (f"I want {topping1} and {topping2}")
# make_order("Cheese", "Pepperoni")
#     print ("Choose the toppings.")
#     input ("Topping 1: ")
#     input ("Topping 2: ")
#     input ("Topping 3: ")

def make_drink():
    print ("d")
    
def make_side():
    print ("f")

def make_packaging():
    print ("d")