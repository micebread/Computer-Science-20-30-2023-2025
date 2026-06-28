#Prog: Functions
#Name: Cyberlit Silva
#Date: April , 2024
#Desc: Math questions.

#Note: to add on a value, type valure += # (ex. score += 1)
#Note: make it print out the

import random
score = 0


run = input("Are you good at math? 'Yes' or 'No': ")

#Loop to continue to next question
while run == "Yes":
    print ("Answer these questions then!\n")
    
    #Function 
    def great_nmbr(x, y):
        x = random.randint(1,100)
        y = random.randint(1,100)
        if x > y:
            return x
        else:
            return y
        print (x)
    # great_nmbr(random.randint(1,100),random.randint(1,100))

    # if answer == greatest:

    def even_odd(a):
        if a % 2 == 0:
            return True
        else:
            return False
    a = random.randint(1,100)
    answer3 = input("Is {} even or odd? " .format(a))
#     answer3 = True or False
    if (a) == True:
        print("It is even.")
    else:
        print ("It is odd.")
#     if even_odd == answer3:
#         score += 1
#         print ("Good job! Your current score is {}." .format(score))
#     if even_odd != answer3:
#         print ("Wrong! Nice try.")
        
    print (" ")

    def getdouble(y):
        return y*x
    x = random.randint(1,100)
    answer = input("What is double of {}? " .format(x))
    answer = int(answer)
    a = getdouble(2)
    if answer == a:
        print ("Good job! That was the right answer.")
        score += 1
        print ("Your current score is {}." .format(score))
    if answer != a:
        print ("Wrong! The answer was {}. Nice try." .format(a))

    print(" ")
    run = input("Do you want to continue? ")

#End of loop:
else:
    print("Ok.")

#after every question
#score += 1
#print ("Your current score is {}." .format(score)