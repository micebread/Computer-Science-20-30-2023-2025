#Prog: Dictionary
#Name: Cyberlit Silva
#Date: April 14, 2024
#Desc: Dictionaries of my favourite things.
#Note: New technique is at the bottom.

print("My current favourite anime/manga is Undead Unluck!")
print ("Dictionary 1: Favourite negators from Undecease Unfortunate.\n")

#Dictionary of keys:values.
Deniers = {"Izumo":"Unfortunate","Ando":"Undecease","Juice":"Unmoral","Kowloon":"Unage",
           "Chamber":"Unalt","Kuno":"Un[INVESTIGATING]","Mirah":"Unreliable","Yamaoka":"Unfragile",
           "Vorgeil":"Un[CONFIDENTIAL]","Datz":"Unview"}

#Appending new value to keys. The word in the braces is the key, while the word that equals to is the value.
Deniers["Kuno"]="Unwho"
Deniers["Vorgeil"]="Unoverlook"

#Loop to reference the entries in the dictionary.
#Keeps checking the keys in the dictionary.
for Codename in Deniers:
    Ability = Deniers[Codename]
#Calls all the values of each key Ability.
    print ("{}'s ability is {}." .format(Codename,Ability))
print(" ")
#Codes below are the same as the ones above, just different keys, values, and topics.

print("My current favourite game is Pilgrammed from Roblox!")
print("Dictionary 2: My favourite weapon drops in Pilgrammed.\n")

#Dictionary:
Weapons = {"Prism Troll":"Prism Lance", "Granny":"Megaton Maul",
           "Abominable Snowman":"Blizzard Greatbow","King Army": "Prime Brand",
           "Old Fart":"Shroomerang","Copper Ant":"Zap Antenna","Snow Cultist":"Snow Shatters",
           "Shock Marauder":"Sundowners","Bigfish":"Spark Scale","False Believer":"Rusty Bell"}
#Appends:
Weapons["Snow Cultist"]="Snowflurry"
Weapons["Bigfish"]="Trident"

#Loop:
for Boss in Weapons:
    Drop = Weapons[Boss]
    print ("{} drops the {}." .format(Boss,Drop))
print (" ")

print("My current favourite book series is Wings of Fire!")
print("Dictionary 3: Protagonists of books 1-10 in the Wings of Fire series.\n")

#Dictionary:
Species = {"Book 1":"Clay","Book 2":"Anemone","Book 3":"Glory",
           "Book 4":"Starflight","Book 5":"Qibli","Book 6":"Moonwatcher",
           "Book 7":"Winter","Book 8":"Peril","Book 9":"Kinkajou","Book 10":"Qibli"}
#Appends:
Species["Book 2"]="Tsunami"
Species["Book 9"]="Turtle"

#New technique:
Species["Book 11"]="Blue"
del Species["Book 11"]
#Deletes both the key and value. (Without needing to type out the value too.)

#Loop:
for Book in Species:
    Dragon = Species[Book]
    print ("{}'s protagonist is {}." .format(Book,Dragon))