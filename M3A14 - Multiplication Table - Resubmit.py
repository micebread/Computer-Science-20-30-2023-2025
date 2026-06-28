#Name: Cyberlit Silva
#Program Name: Multiplication Table
#Date Completed: April 3, 2024
#Desc: Generate a multiplication table for a number.

# Inputs of the number the user picks.
Usernumber = input("Pick a number: ")
Usernumber = int(Usernumber)
# Users input is changed to an integer so that its not a string and the number can be multiplited with.

print (" ")
print ("Here's a multiplication table for", Usernumber,".")
# A loop that continues printing equations with the users input until the range of the numbers being multiplied with reaches 10.
for x in range(1,11):
    print(Usernumber, "x", x,"=", Usernumber*x)