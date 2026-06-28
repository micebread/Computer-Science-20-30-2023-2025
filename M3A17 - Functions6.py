#Name: Cyberlit Silva
#Prog: Functions
#Date: April 22, 2024
#Desc: Functions for math questions.

import random
score = 0

#Function 1:
def introduction(name1, name2):
    print (f"Hallo, {name1} {name2}!")
# f" defines the paramaters in the header of the function.
    
name1 = input("Your first name - ")
name2 = input("Your last name - ")
Fullname = ((name1)+" "+(name2))
introduction(name1, name2)
#Calls and prints the function (introduction)

print(" ")
print ("Let's try these math questions!\n")

#Function 2:
def qdouble(a):
#Assigns a value, which turns into a variable.
    
    return a*2
#Returns the value which is assigned inside the function.

b = qdouble(random.randint(1,25))
# New variable with its value of a random number from a range of 1-25.

#User input:
answer1 = input(f"{b} ÷ 2 = " )
answer1 = int(answer1)
#Changes the input into an integer.

print ("The answer is {}." .format (int((b)/2)))
#int so that b/2 is not a float.

#Conditionals for the results of the input and the answer.
if answer1 == ((b)/2):
    print (f"Good job {Fullname}! That was the right answer.")
    score += 1
    print (f"You gained 1 point! Your current score is {score}.")
else:
    print (f"You were wrong! Nice try.\nYour current score is {score}!")
print(" ")

#Function 3:
def qgreatest(x, y):
    if x > y:
        return x
    else:
        return y
#Checks which variable is greater when values are assigned.
    
great = qgreatest(11.7, 11.75)
#Assigns a value to x and y.

#User input:
answer2 = input("Type 1 or 2 for which one is greater. 11.7 or 11.75? ")

#Conditionals for the users input and changes it into a number.
if answer2 == "1":
    answer2 = 11.7
if answer2 == "2":
    answer2 = 11.75
print (f"You chose {answer2}.")
print (f"The greater number was {great}!")

#Conditionals for the users input and the answer.
if answer2 == great:
    print(f"Good job {name1} {name2}! That was the right answer.")
    score += 1
    print (f"You gained 1 point! Your current score is {score}.")
else:
    print (f"You were wrong! Nice try.\nYour current score is {score}.")
print(" ")


#Function 4:
def qeven_odd(c):
    if c % 2 == 0:
#Modulus, if the remaining number is 0 when its divided.
        return True
    else:
        return False

#User input:
answer3 = input("Is 27 even or odd? Type 1 for even, and 2 for odd. ")

#Boolean:
if qeven_odd(27) == True:
    print ("It is even.")
else:
    print ("It is odd.")
    
if answer3 == "2":
    print (f"Good job {name1} {name2}! That was the right answer.")
    score += 1
    print (f"You gained 1 point! Your current score is {score}.")
else:
    print (f"You were wrong! Nice try.\nYour current score is {score}.")
    
print (" ")
if score == 0:
    print ("You scored a 0 out of 3. Womp womp.")
if score == 1:
    print ("You scored a 1 out 3! Looks like you'll need to study more math.")
if score == 2:
    print ("You scored a 2 out of 3! Great job, you're almost there!")
if score == 3:
    print ("You scored a 3 out of 3! Excellent job! You are amazing at math!")