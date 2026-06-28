#Prog: Months Days
#Name: Cyberlit Silva
#Date: May , 2024
# Desc: Days in each month.

months = {1:"January", 2:"February", 3:"March", 4:"April", 5:"May", 6:"June", 7:"July", 8:"August", 9:"September", 10:"October", 11:"November", 12:"December"}
for month in months:
    number = months[month]

run = input("type '1' to start, or '2' to exit: ")
print(" ")

#start of loop
while run == "1":
    user_input = input("type a number from 1 - 12 for the days in the month: ")
# 
#     if user_input == number and 1 or 3 or 5 or 7 or 8 or 10 or 12:
#         print ("{} has 31 days" 
#     if user_input == 4 or 6 or 9 or 11:
#         print (f"{month = user_input} has 28 days")
#     if user_input == 2:
#         print (f"{month = user_input} normally has 28 days but 29 days on leap year, which was this year.")
#         

    print(" ")
    run = input("type '1' to start, or '2' to exit. ")
    
if run == "2":
    print("you exited.")
# end of loop