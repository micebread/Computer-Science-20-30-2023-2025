#Prog: Numerators and Denominators
#Name: Cyberlit Silva
#Date: May 16, 2024
#Desc: If your numerator is divisible by your denominator.

run = input("Type 1 to continue or 2 to exit: ")

#Forever loop to continue doing inputs:
while run == '1':
    #User inputs for the numerator and denominator. Changed into integers instead of a string, so the numbers can be divided.
    numerator = int(input("Numerator: "))
    denominator = int(input("Denominator: "))

    #Error message: Conditional checking if either the inputs are below 0. (negative numbers)
    if numerator < 0 or denominator < 0:
        print("Only choose positive numbers. (No negative numbers - ex. -1, -2, etc)")

    #Conditional if both inputs are positive/any number thats above 0.
    else:
        #Function assigned with the value: numerator
        def dividing(numerator):
            #Conditional checking if the remaining number of the numerator/denoinator is 0, which returns true.
            if numerator % denominator == 0:
                return True
            #Conditional checking if the remaining number is not 0. (Decimals)
            else:
                return False
        print (" ")
    
        #Conditional comparing if the function (dividing) returned TRUE.
        if dividing(numerator) == True:
            print ("True.")
            #Numerator/denominator changed into an integer, so the output is not a float. 
            print (f"{numerator} is divisible by {denominator}. The answer would be {(int(numerator/denominator))}.\n")
    
        #Conditional checking if the function (dividing) returned FALSE.
        else:
            print ("False.")
            print(f"{numerator} is NOT divisible by {denominator} because it would equal a decimal.\n")
        
        #Input to loop again.
        run = input("Type 1 to continue or 2 to exit: ")
        
#End of loop.
else:
    print("You exited.")