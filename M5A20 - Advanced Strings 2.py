#Prog: Advanced Strings 2
#Name: Cyberlit Silva
#Date: May 2, 2024
#Desc: Printing backwards but starting and ending on a specific value.

Splat = ("Splatgoo on Roblox is a really good Splatoon fan game.")

print ("Original:")
print (Splat)
print (" ")

print ("Reverse and starting/ending on the t's:")
print (Splat[Splat.rfind("t")-1:Splat.find("t"):-1])
#Splat.rfind("t") finds the "t" and returns the last place of where it's found (the last "t")
#Splat.find("t") finds the first "t" and returns it.
#:-1 prints the variable backwards by going a value down.
#I had to put -1 since .rfind would still print the last "t".
