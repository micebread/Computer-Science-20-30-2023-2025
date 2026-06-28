#Prog: Chess Columns
#Name: Cyberlit Silva
#Date: May , 2024
#Desc: Choose a column on a chess board to see if it's on a black or white square.


print ("Choose a number from 1 - 8.")
user_input1 = int(input("Column 1: "))
user_input2 = int(input("Column 2: "))
print (" ")

print (f"You chose column {user_input1}, {user_input2}.")

if user_input1 not in range(1, 9) or user_input2 not in range(1, 9):
    print("Invalid. (Not even on the chess board.) Only choose numbers from 1 - 8.")
    
elif user_input1 and user_input2 in range(1, 9):
    if user_input1 % 2 == 0 and user_input2 % 2 > 0:
        print ("White")

    elif user_input1 % 2 == 0 and user_input2 % 2 == 0:
        print ("Black")

    elif user_input1 % 2 > 0 and user_input2 % 2 > 0:
        print ("Black")

    elif user_input1 % 2 > 0 and user_input2 % 2 == 0:
        print ("White")
    