#Prog: Advanced Functions 3
#Name: Cyberlit Silva
#Date: May , 2024
#Desc:

num1 = 0
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
run = ("continuing")

while run == ("continuing"):
    Letter = input("Pick a letter from a - h : ")
    Number = int(input("Pick a numbr from 1 - 8 : "))
    print (f"You chose {Letter}{Number}.\n")
    
    def FalseTrue(Number):
        if Number not in range(1, 9) or Letter not in letters:
            return False
        else:
            return True
    
    if FalseTrue(Number) == True:
        
        print ("That's a legal move.")
        run = ("end")
        print(f"These are the possible moves you can do as a rook. (Excluding {Letter}{Number})")
        for i in letters:
            print(i, end=(f"{Number} "))
        for x in range(1, Number):
            print(f"{Letter}{x}", end=" ")
        for x in range(Number+1, 9):
            print(f"{Letter}{x}", end=" ")
            
    elif FalseTrue(Number) == False:
        print ("That's not a legal move. Try again. \n")