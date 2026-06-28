#Prog: Functions
#Name: Cyberlit Silva
#Date: April , 2024
#Desc: 

#Note: to add on a value, type valure += # (ex. score += 1)

import random
score = 0

print ("Are you good at math?")
print (" ")

#Function 
def great_nmbr(x, y):
    if x > y:
        return x
    else:
        return y
greatest = great_nmbr(random.randint(1,100),random.randint(1,100))
print (greatest)

def even_odd(a):
    if a % 2 == 0:
        return True
    else:
        return False
if even_odd(random.randint(1,100)) == True:
    print("Even")
else:
    print("Odd")

        