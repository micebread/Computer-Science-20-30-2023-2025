#Name: Cyberlit Silva
#Prog: Lists
#Date: April 9, 2024
#Desc: A list of data types.

print ("Here is a list of items and their data types.")
print (" ")
Datlist = [1452, 11.23, 1+2j, True, 'w3resource', (0, -1), [5, 12], {"class":'V', "section":'A'}]

for index in range(0, len(Datlist)):
    print((Datlist[index]), "is a", type(Datlist[index]))
#To make it say the type for each one,
#I just had it print out the datalist again
#but since the type command is there-
# it changed all of the items to their types.
#(I don't know if that made sense but it worked :D)