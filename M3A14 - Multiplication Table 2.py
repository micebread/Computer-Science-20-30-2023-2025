#Name: Cyberlit Silva
#Program Name: Multiplication Table
#Date Completed: April 3, 2024
#Desc: Generate a multiplication table for a number.

# Inputs for users number.
Usernumber = input("Pick a number: ")
Usernumber = int(Usernumber)
# Changed to an integer so that the input is not a string and can be multiplied with.

print (" ")
print ("Here's a multiplication table for", Usernumber,".")
for x in range(1,11):
    print(Usernumber, "x", x,"=", Usernumber*x)
# Equations loop until the range of the numbers being multiplied with reaches 10.
