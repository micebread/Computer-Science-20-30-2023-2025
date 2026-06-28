#Prog: Advanced Functions 2
#Name: Cyberlit Silva
#Date: May , 2024
#Desc:


letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']

def asd():
    Letter = input("Letter: ")
    Number = int(input("Number: "))
    print (f"You chose {Letter}{Number}.\n")

    if Number  not in range(1, 9) or Letter not in letters:
        return False
    else:
        return True

if asd() == True:
    print ("That's a legal move.")
    #End loop
    
elif asd() == False:
    print ("That's not a legal move.\n")
    #Loop here (how?)