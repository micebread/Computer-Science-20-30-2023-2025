#Prog: Advanced Functions 3
#Name: Cyberlit Silva
#Date: May 29, 2024
#Desc: Chess Rook moves

#A list of items as letters from a - h.
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
#Variable for a loop.
run = ("continuing")

#Forever loop that continues while the variable (run) is "continuing".
while run == ("continuing"):
    #User inputs for the columns (letters) and rows (numbers) on the chess board.
    Letter = input("Pick a letter from a - h : ")
    #Input for number is changed to an integer instead of a string.
    Number = int(input("Pick a numbr from 1 - 8 : "))
    print (f"You chose {Letter}{Number}.\n")
    
    #Function with the value of the users input for the number.
    def FalseTrue(Number):
        #Conditional that returns False if the users input for the number
        #is not in the range of 1 - 9, OR if the letter is not in the list of letters. (a - h, eg. "k")
        if Number not in range(1, 9) or Letter not in letters:
            return False
        #Conditional that does the opposite of the conditional above.
        #(Returns True if IN range of 1-9 and a-h)
        else:
            return True

    #Conditional calling the function (FalseTrue), checks if it returned True.
    if FalseTrue(Number) == True:
        print ("That's a legal move.")
        run = ("end")
        print(f"These are the possible moves you can do as a rook. (Excluding {Letter}{Number})")
        #Loop calling items in the list of letters.
        for i in letters:
            #End= is after each item is printed out.= (Prints the number and a space)
            print(i, end=(f"{Number} "))
        #Loop for a range of numbers until it reaches the Number input
        for x in range(1, Number):
            print(f"{Letter}{x}", end=" ")
        #Loop for a range of numbers that starts at the Number input and until to 9.
        for x in range(Number+1, 9):
            print(f"{Letter}{x}", end=" ")
            
        #End of loop:
        #Changes the variable (run) to "end" which ends the forever loop because the variable is no longer "continuing".
        run = ("end")
    
     #Conditional doing the same as above, checks if it returend False.
    elif FalseTrue(Number) == False:
        print ("That's not a legal move. Try again. \n")
        #Forever loop continues here as the value for the loop does not change.