#Prog: Dictionary
#Name: Cyberlit Silva
#Date: April 14, 2024
#Desc: Dictionaries of my favourite things.

#Dictionary 1:
print("My current favourite anime/show is Undead Unluck!")
print ("Dictionary 1: Favourite negators from Undecease Unfortunate. (I changed their names because it's funny)")
print (" ")
Deniers = {"Izumo":"Unfortunate","Ando":"Undecease","Juice":"Unmoral","Kowloon":"Unage",
           "Chamber":"Unalt","Kuno":"Un[INVESTIGATING]","Mirah":"Unreliable","Yamaoka":"Unfragile",
           "Vorgeil":"Un[CONFIDENTIAL]","Datz":"Unview"}

#Appending new value to keys.
Deniers["Kuno"]="Unwho"
Deniers["Vorgeil"]="Unoverlook"

#
for Codename in Deniers:
    Ability = Deniers[Codename]
    print ("{}'s ability is {}." .format(Codename,Ability))
print(" ")

print("My current favourite game is Pilgrammed from Roblox!")
print("Dictionary 2: My favourite weapon drops in Pilgrammed.")
print(" ")
Weapons = {"Prism Troll":"Prism Lance", "Granny":"Megaton Maul",
           "Abominable Snowman":"Blizzard Greatbow","King Army": "Prime Brand",
           "Old Fart":"Shroomerang","Copper Ant":"Zap Antenna","Snow Cultist":"Snow Shatters",
           "Shock Marauder":"Sundowners","Bigfish":"Spark Scale","False Believer":"Rusty Bell"}
Weapons["Snow Cultist"]="Snowflurry"
Weapons["Bigfish"]="Trident"

for Boss in Weapons:
    Drop = Weapons[Boss]
    print ("{} drops the {}." .format(Boss,Drop))
print (" ")

print("My current favourite book series is Wings of Fire!")
print("Dictionary 3: Protagonists of books 1-10 in the Wings of Fire series.")
print(" ")

Species = {"Book 1":"Clay","Book 2":"Anemone","Book 3":"Glory",
           "Book 4":"Starflight","Book 5":"Qibli","Book 6":"Moonwatcher",
           "Book 7":"Winter","Book 8":"Peril","Book 9":"Kinkajou","Book 10":"Qibli"}
Species["Book 2"]="Tsunami"
Species["Book 9"]="Turtle"
for Book in Species:
    Dragon = Species[Book]
    print ("{}'s protagonist is {}." .format(Book,Dragon))