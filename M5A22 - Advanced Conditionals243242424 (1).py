#Prog: Equal Numbers
#Name: Cyberlit Silva
#Date: May 10, 2024
#Desc: See how many numbers you input are equal.


#User's input for a loop. (Start/continue)
run = input("Type 1 to start or 2 to exit: ")
print(" ")


#A forever loop that happens when the input for the variable(run) is "1".
while run == "1":
    
    #User's inputs for 3 numbers. Changed into integers
    user_input1 = input("Number 1: ")
    user_input2 = input("Number 2: ")
    user_input3 = input("Number 3: ")
    print (" ")
    
    alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    
    alphabet = letter in alphabet
    if letter in (user_input1 or user_input2 or user_input3):
        print ("There are invalid characters. You have to pick a number for all of them. (No letters!)\n")
        
    elif letter not in user_input1 and letter not in user_input2 and letter not in user_input3:
        #Conditional comparing all three inputs if they're equal.
         if user_input1 == user_input2 == user_input3:
            print("3 numbers you chose were equal.\n")
        
        #Conditional checking if first conditional was not true. Checks if pairs of the user's input are equal.
        elif user_input1 == user_input2 or user_input1 == user_input3 or user_input2 == user_input3:
            print("2 numbers you chose were equal.\n")
         
        #Conditional checking if all numbers are different.
        elif user_input1 != user_input2 != user_input3:
            print("None of the numbers you chose were equal or has invalid characters.\n")