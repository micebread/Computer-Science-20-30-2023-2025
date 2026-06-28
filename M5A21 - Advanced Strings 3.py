#Prog: Advanced String 3
#Name: Cyberlit Silva
#Date: May 6, 2024
#Desc: Replacing every o except the first and last.

Splat = ("Splatgoo on Roblox is a really good Splatoon fan game.")

print ("Original:")
print (Splat)
print (" ")

print ("Replacing:")
print (Splat.replace("o", "O",(Splat.count("o")-1)).replace("O","o",1))
#Splat.replace returns the string, the value ("o") is replaced with ("O")
# and only changes up to the number of how many o's there are, and excludes the last one (-1)
#The second .replace returns also replaces all the Os with o, but only the first instance.