#Prog: Advanced Strings 1
#Name: Cyberlit Silva
#Date: May 1, 2024
#Desc: Printing two words but in reverse.

v1 = "Connie Nech"

print("Original:")
print(v1)
print(" ")

print("Last name first name:")
print((v1[v1.find("N"):v1.find("h")+1]) + " " + (v1[:v1.find("e")+1]))
#Finding where "N" is first found, and continues printing the letters until "h" is found.
#It doesn't print "h" so 1 is added to move the location to after "h".
#The same thing goes for the code for "Connie",
#except it finds the start of the variable and ends after the "e".