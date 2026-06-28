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
   use = input("type ")
   use = int(use)
   if use == number:
       print (month)
   
   
print(" ")
run = input("type '1' to start, or '2' to exit. ")
    
if run == "2":
    print("you exited.")
# end of loop