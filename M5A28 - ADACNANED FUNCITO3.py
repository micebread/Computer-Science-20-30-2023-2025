#Prog: Advanced Functions 3
#Name: Cyberlit Silva
#Date: May , 2024
#Desc:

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
        print("These are the possible moves you can do as a rook.")
        for i in letters:
            print (i, end=(f"{Number} "))
                
#             print(i[1:((Letter) in letters)], end=" ")
#             print((letters[1:(i.find(Letter))]), end=" ")
    
    elif FalseTrue(Number) == False:
        print ("That's not a legal move. Try again. \n")