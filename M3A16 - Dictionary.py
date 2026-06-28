#Prog: Dictionary
#Name: Cyberlit Silva
#Date: April, 2024
#Desc:

print ("Dictionary 1: Favourite deniers from Undecease Unfortunate.")
print (" ")
Deniers = {"Izumo":"Unfortunate","Ando":"Undecease","Juice":"Unmoral","Kowloon":"Unage",
           "Chamber":"Unalt","Kuno":"Un[INVESTIGATING]","Mirah":"Unreliable","Yamaoka":"Unfragile",
           "Vorgeil":"Un[CONFIDENTIAL]","Datz":"Unview"}

Deniers["Kuno"]="Unwho"
Deniers["Vorgeil"]="Unoverlook"

for Codename in Deniers:
    Ability = Deniers[Codename]
    print ("{}'s curse is {}." .format(Codename,Ability))
print(" ")

print("Dictionary 2: Favourite weapon drops in Pilgrammed (Roblox).")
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

print("Dictionary 3: Protagonists (The first ones) of each tribe in Wings of Fire books.")
print(" ")

Species = {"Book 1":"Clay","Book 2":"Anemone","Book 3":"Glory","Book 4":"Starflight","Book 5":"Qibli","Book 6":"Moonwatcher","Book 7":"Winter","Book 8":"Peril","Book 9":"Kinkajou","Book 10":"Qibli"}
Species["Book 2"]="Tsunami"
Species["Book 9"]="Turtle"
for Book in Species:
    Dragon = Species[Book]
    print ("{}'s protagonist is {}." .format(Book,Dragon))