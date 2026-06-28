#Prog: C
#Name
#Date
#Desc

months = [" ", "January","February","March","April","May","June","July","August","September","October","November","December"]

run = input("Type 1 to start or 2 to exit: ")
while run == "1":
    month_input = input("Choose a month's number to see how many days it has (Type a number from 1-12): ")
    month_input = int(month_input)

    if month_input == 1 or month_input == 3 or month_input == 5 or month_input == 7 or month_input == 8 or month_input == 10 or month_input== 12:
        print(f"{months[month_input]} has 31 days.")

    elif month_input == 4 or month_input == 6 or month_input == 9 or month_input == 11:
        print(f"{months[month_input]} has 28 days.")

    elif month_input == 2:
        print(f"{months[month_input]} normally has 28 days, but has 29 days on leap years which happens every 4 years.")

    else:
        print("No. Only pick a number between 1 and 12.")
        
    run = input("Type 1 to continue or 2 to exit,")

else:
    print("You exited.")