#Prog: Pokemon Simulator
#Name: Cyberlit Silva
#Date: June 19, 2024
#Desc: Simulate a pokemon battle and more!!!!!!

#NOTES 4 MR BARON: - I couldnt figure out switching between pokemon, so for now its just collecting pokemon because theres no adding/removing pokemon in the party

#Imports the random module
import random

# BASE DATA TYPES (Variables/Lists/Dictionaries) -------------------------------------------------------------------------------
#Variables for pokemons hps
eeveehp = 25
rattatahp = 20
pidgeyhp = 20
caterpiehp = 15

#Lists and dictionary for inventories:
pkmn_pty = []
pkmn_box1 = []
inventory = {}

#List of pokemon you can encounter
wilds = ["Pidgey", "Rattata", "Caterpie"]
#Variable of lists of each pokemons movesets
pkmn133 = ["tackle", "quick attack"]  #Eevee moveset
pkmn016 = ["Tackle", "Gust"]  #Pidgey moveset
pkmn010 = ["Tackle", "String Shot"]  #Caterpie moveset
pkmn019 = ["Tackle", "Tail Whip"]  #Rattata moveset


#BATTLE SEQUENCE ------------------------------------------------------------------------------------------------------
def PKMN_BTL():    #Function for pokemon battle
    print(f"A wild {wild_pkmn} has appeared!\n")
    #Function inside PKMN_BTL for the choices the user can make in the battle.
    def battle_choices():
        #String method that replaces [, ], and ' when (pkmn133) is printed
        eevee_moves = (str(pkmn133).replace("[","").replace("]", "").replace("'",""))
        global eeveehp  #Variable for eevee's hp is global instead of local, so the variable can be called outside of this function.
        print(f"\n{wild_pkmn} HP: {pkmn_hp}    {eevee} HP: {eeveehp}")  #Eevee/Opponent's HP
        if eeveehp <= 0:    #Conditional checking if eevee's hp is less than or equal to 0.
            print(f"\n{eevee} fainted!")
            print(f"\n{username} blacked out...")
            pkmn_center()
        
        elif pkmn_hp <= 0:   #Line 40 ditto.
            print(f"\nThe {wild_pkmn} fainted!")
            print(f"\n{username} won the battle!")
            print(f"\n{username} walks out of the grass...")
            road()
        
        else:     #Conditional that checks if eevee or opponent's hp is anything but 0 and below
            #User input for what they're going to do in the battle (fight the opponent, check the users inventory, escape the battle)
            batt_choice = input(f"What will {username} do? (fight, inventory, run): ")
            
            def pkmn_turn():   #Function for opponent's turn
                pkmn_move = random.choice(moves_list)  #Variable for random choice of attack from the pokemons moveset
                print(f"\nIt's {wild_pkmn}'s  turn!")
                #Conditionals for opponents attack options:
                if pkmn_move == move_1:
                    print(f"{wild_pkmn} used {move_1}")
                    print(f"It did 5 damage to {eevee}!\n")
                    global eeveehp   #Varibale for eevee's hp is changed to global again since it's local in this function
                    eeveehp -= 5    #Eevee's hp goes down by 5 points
                    battle_choices()
                    
                elif pkmn_move == move_2:
                    print(f"{wild_pkmn} used {move_2}")
                    print(f"It did 3 damage to {eevee}!\n")
                    eeveehp -= 3
                    battle_choices()
                    
            def turns():   #Function for the order of the turns in the fight
                if batt_choice == "fight":
                    pkmn_turn() #If Eevee fights first, it's the opponents turn
                else:
                    battle_choices()  #If opponent takes a turn before Eevee (ex. User chooses an item first, prompting opponent to take a turn)
                    
            def eevee_turn():    #Function for Eevee's turn
                global eeveehp  #Line 63 ditto
                eevee_fight = input(f"What will {eevee} do? ({eevee_moves}): ")  #User input for choosing Eevee's attack
                if eevee_fight == "tackle": 
                    print(f"\n{eevee} used Tackle!")
                    print(f"It did 5 damage to {wild_pkmn}.")
                    global pkmn_hp
                    pkmn_hp -= 5
                    turns()
        
                elif eevee_fight == "quick attack":
                    print(f"\n{eevee} used Quick Attack!")
                    print(f"It did 3 damage to {wild_pkmn}.")
                    pkmn_hp -= 3
                    turns()
                
                elif eevee_fight == "rest":
                    if "Rest" in pkmn133:   #Conditional checking if "Rest" is in the list pkmn133 (Eevee's moveset)
                        if eeveehp == 25:   #Conditional checking if eevee is already at max health, prompting eevee's turn to loop
                            print(f"\n{eevee} is already at max health!\n")
                            eevee_turn()
                        
                        elif eeveehp == 24:   #Conditionals below are Eevee healing when Rest is used. Rest heals 3 HP at max, so these are so that Eevee's health doesn't go over 25.
                            print(f"\n{eevee} used Rest!")
                            print(f"\yn{eevee} took a quick rest to heal 1 HP...\n")
                            eeveehp +=1
                            print(f"{eevee} HP: {eeveehp}\n")
                            turns()
                            
                        elif eeveehp == 23:
                            print(f"\n{eevee} used Rest!")
                            print(f"\n{eevee} took a quick rest to heal 2 HP...\n")
                            eeveehp += 2
                            print(f"{eevee} HP: {eeveehp}\n")
                            turns()
                            
                        else:
                            print(f"\n{eevee} used Rest!")
                            print(f"\n{eevee} took a quick rest to heal 3 HP...\n")
                            eeveehp += 3
                            print(f"{eevee} HP: {eeveehp}\n")
                            turns()
                            
                    else:  #If Rest is not in Eevee's moveset
                        print(f"\n{eevee} does not know that move...\n")
                        eevee_turn()
                        
                else:  #Error message, loops user choice for eevee's move (users input has to be exactly written as choices given to them)
                    print("Huh? Say that again?")
                    eevee_turn()
                    
            if batt_choice == "inventory":  #If user chose inventory
                catch_chance = random.randint(1, 2)  #Variable for random integer from 1-2  (50/50 chance)
                print("INVENTORY:",(str(inventory).replace("{","").replace("}", "").replace("'","")),"\n")  #String method that replaces {, }, and ' when (inventory) is printed
                use_item = input("Use Pokèballs or Potions?: ")  #User input if user wants to use a pokeball or potion
                if use_item == "pokeballs":  #Same thing but checking if they want to use the pokeball
                    use_ball = input("Use Pokeball? (yes/no): ")  #User input for ^^^
                    if use_ball == "yes":
                        if inventory["Pokèballs"] == 0:  #First checks if user currently has no pokeballs
                            print(f"\n{username} doesn't have any more Pokèballs!\n")
                            battle_choices()
                        
                        else:  #Checks if users amount of pokeballs is over 0
                            print(f"\n{username} used a pokeball on {wild_pkmn}!")
                            inventory["Pokèballs"] -= 1   #Subtracts one pokeball from inventory
                            if catch_chance == 1:   #Checks if the catch chance is 1
                                print(".\n.\n.")
                                print(f"{wild_pkmn} has been caught!\n")
                                caught_pkmn = input(f"What would you like to name your {wild_pkmn}?: ").title()   #User input for their caught pokemon, string method that titles the name given to pokemon
                                print(f"\n{caught_pkmn} has been added to Box 1.")
                                pkmn_box1.append(caught_pkmn)   #List method that adds item(the caught pokemon) into the list
                                print(f"\n{username} walks out of the grass.")
                                road()  #User exits the battle
                                
                            elif catch_chance == 2:  #Line 144 ditto but if 2
                                print(".\n.\n.")
                                print(f"{wild_pkmn} got out of the ball!")
                                pkmn_turn()   #User took a turn, so now its the opponents turn.
                                
                    elif use_ball == "no":  #If user doesn't want to use a pokeball. Loops user choice in battle
                        battle_choices()
                        
                elif use_item == "potions":   #If user chooses potions
                    if "Potions" in inventory:  #Checks if "Potions" (same as item) in inventory (List)
                        use_potion = input("Use potion? (yes/no): ")  #User input for if user really wants to use a potion
                        #Conditionals below are the same as ones for using a pokeball above
                        if use_potion == "yes":
                            if inventory["Potions"] == 0:
                                print(f"\n{username} doesn't have any more potions!")
                                battle_choices()
                                
                            else:
                                if eeveehp == 25:  #25 HP is eevee's max health. Error occurs if player wants to heal when eevee hp is at max. (no potion is used and user battle choice is looped)
                                    print(f"\n{eevee} is already at max HP!")
                                    battle_choices()
                                    
                                else: 
                                    print(f"\n{username} used a potion on {eevee}!")
                                    inventory["Potions"] -=1
                                    #Eevee's health is restored the same as using rest, but max healing for a potion is 5 HP
                                    if eeveehp == 24:
                                        eeveehp += 1
                                    elif eeveehp == 23:
                                        eeveehp += 2
                                    elif eeveehp == 22:
                                        eeveehp += 3
                                    elif eeveehp == 21:
                                        eeveehp += 4
                                    else:
                                        eeveehp += 5
                                    print(f"\n{eevee}'s health is now at {eeveehp} HP.")
                                    pkmn_turn()  #Counts as users turn, so opponent takes the next turn
                                    
                        if use_potion == "no":
                            battle_choices()
                            
                    elif "Potions" not in inventory:  #Error message if user has no potions (user didnt previously buy potions at the shop in the pokemon center
                        print(f"\n{username} does not have any potions!")
                        battle_choices()
                        
                else: #Another error message for picking between pokeball/potion
                    print("\nSay that again?")
                    battle_choices()
                    
            elif batt_choice == "fight":  
                eevee_turn()
            
            elif batt_choice == "run":
                print(f"\n{username} successfully escaped the battle!")
                print(f"\n{username} walks out of the grass.")
                road()   #User exits the battle
                
            else:  #Another error message for user choices in the battle
                print("Huh?")
                battle_choices()            
    battle_choices()
 

#ROAD CHOICES/PLACES ----------------------------------------------------------------------------------------------------------
def pkmn_center():  #Function for introduction when user enters the pokemon center
    print(f"\n{username} enters the Pokèmon Center...\n")
    print('NURSE JOY: "Welcome to the Pokèmon Center!"')
    center_choices()
    
def center_choices():   #Function for what user does in the pokecenter
    center_choice = input(f"What will {username} to do? (heal, box, shop, leave): ")   #User choices for choices in pokecenter
    def shopping():    #Function for user entering the shop in pokecenter
            shop_choice = input('SHOPKEEPER: "What would you like to buy?"(pokeballs, potions, leave): ')  #User input for things they can buy in the shop
            if shop_choice == "pokeballs":  
                if inventory["Pokèballs"] == 5:   #Checking if user already has 5 pokeballs (5 is maximum for both pokeballs and potions)
                    print('\nSHOPKEEPER: "Sorry, the maximum Pokèballs you can have is 5."\n')
                    center_choices()   #Loops to function (by calling it) for choices of things to buy
                    
                elif inventory["Pokèballs"] < 5:   #Checking if quantity of pokeballs is below 5
                    inventory["Pokèballs"] = 5   #Replenishes pokeballs by changing the quanity (value) of pokeballs (key) in inventory {dictionary}
                    print(f"\n{username} replenished their Pokèballs. (5 Pokèballs)\n")
                    print('SHOPKEEPER: "Thank you for shopping! We hope to see you again!"\n')
                    center_choices()
                    
            elif shop_choice == "potions":   #If user wants to buy potions
                if "Potions" not in inventory:   #Checks if any item called "Potions" is not in inventory
                    inventory["Potions"] = 5   #Appends Potions (key) to inventory (dictionary) and makes the quantity (value) 5.
                    print(f"\n{username} has obtained 5 potions!\n")
                    print('SHOPKEEPER: "Thank you for shopping! We hope to see you again!"\n')
                    center_choices()
                    
                else:   # If Potions already in inventory
                    if inventory["Potions"] == 5:   #Error message if user already has max potions
                        print('SHOPKEEPER: "Sorry, the maximum potions you can have is 5."\n') 
                        center_choices()
                        
                    elif inventory["Potions"] < 5:   #If quantity of potions below 5
                        inventory["Potions"] = 5
                        print(f"\n{username} replenished their potions.")
                        center_choices()
                        
            elif shop_choice == "leave":   #User input to exit the shop, leads back to pokemon center
                print('\nSHOPKEEPER: "Goodbye!"')
                center_choices()
                
            else:
                print('\nSHOPKEEPER: "What was that?"')  #Error message, prompting the user to redo their input
                shopping()
                
    if center_choice == "heal":
        nurse_joy()  #Calls function for nurse joy interaction
        
    elif center_choice == "box":   #Checking the users box/pc (or pokemon they caught. they cant be taken out)
        print(f"\n{username} boots up the PC...")
        print(f"BOX 1:",(str(pkmn_box1).replace("[","").replace("]", "").replace("'","")),"\n")   #String method that replaces [, ], and ' when pkmn_box1 (list) is printed
        center_choices()
    
    elif center_choice == "shop":   #Conditional for entering the shop
        print(f"\n{username} walks up to the shop counter...\n")
        print('SHOPKEEPER: "Hello!"\n')
        shopping()   #Calls the function for entering the shop. function for shop is defined before this conditional ^^^^ so that an error does not occur.
                
    elif center_choice == "leave":   #Leaving the pokemon center
        print(f"\n{username} leaves the Pokèmon Center...")
        road() 
    
    else:
        print("Say that again?")   #Error message if user input for choice in the pokemon center is differnt than the choices given to them (checks if the conditionals above is false)
        center_choices()   #Loops to choices in pokemon center
        
def nurse_joy():   #Function for interactions with Nurse Joy
    heal_choice = input('\nNURSE JOY: "Would you like me to heal your Pokèmon?"(yes/no): ')   #User input for if user wants to heal their Eevee
    if heal_choice == "yes":   #If use wants to heal their Eevee
        global eeveehp  #eeveehp (variable) is also local here, so it's changed to global
        if eeveehp == 25:   #25 HP is max health for Eevee
            print('NURSE JOY: "Oh! Your Eevee is already at full health."\n')
            center_choices()   #Loops back to function for choices in pokemon center
            
        else:   #If eeveehp is below 25
            eeveehp = 25   #Changes variable to 25 (max HP)
            print(f"\n{eevee}'s health has been restored to {eeveehp} hp.\n")
            print('NURSE JOY: "We hope to see you again!"\n')
            center_choices()   #Loops back to function for choices in pokemon center in case if user wants to do another thing in the center
        
    elif heal_choice == "no":   #If user doesn't want to heal their Eevee
        print('NURSE JOY: "Oh, alright. We hope to see you again!"\n')
        center_choices()   #Loops back to function for choices in pokemon center
        
    else:   #Another error message if user input is anything other than yes/no
        print('NURSE JOY: "I\'m sorry what was that?"')
        nurse_joy()    #Loops back to interaction with Nurse Joy
    
def tall_grass():  #Function for entering the tall grass
    global wild_pkmn, pkmn_hp, move_1, move_2, moves_list   #local variables changed to global so they can be used in the battle function (PKMN_BTL)
    wild_pkmn = random.choice(wilds)   #Method for randomly choosing a pokemon (item) from the wilds (list)
    #Series of conditionals for changing the pokemon and moveset of the opponent in the battle (PKMN_BTL)
    if wild_pkmn == "Pidgey":
        pkmn_hp = pidgeyhp   #Makes the opponenthp the same as the chosen pokemon, variable for the pokemons hp already set in the start of program
        move_1 = pkmn016[0]  #Makes the variable(move_1) the same as the first item (move) in the list (pkmn016 - pidgeys moveset)
        move_2 = pkmn016[1]   #Ditto
    elif wild_pkmn == "Rattata":
        pkmn_hp = rattatahp
        move_1 = pkmn019[0]
        move_2 = pkmn019[1]
    elif wild_pkmn == "Caterpie":
        pkmn_hp = caterpiehp
        move_1 = pkmn010[0]
        move_2 = pkmn010[1]
    moves_list = [move_1, move_2]   #Opponents moveset, set into a list so that the move can be randomly chosen in the battle
    encounter_chance = random.randint(1, 10)   #Method for variable to random integer from 1-10 
    
    print(f"\n{username} walks through the grass...\n")
    if encounter_chance == 1 or encounter_chance == 2 or encounter_chance == 3 or encounter_chance == 4 or encounter_chance ==5:   #If the encounter is 1-5
        print("Nothing appeared...\n")
        road()  #Loops back to user on the road
        
    elif encounter_chance == 6 or encounter_chance == 7 or encounter_chance == 8 or encounter_chance == 9:   #If the encounter number is 6-9
        PKMN_BTL()   #calls function for pokemon battle
        
    elif encounter_chance == 10:   #If the encounter number is 10 (1 in 10 chance)
        print(f"\n{username} found an HM (Rest)!")
        if "rest" in pkmn133:   #Checks if item ("rest") is already in list (pkmn133 - eevees moveset)
            print(f"\n{eevee} already learned Rest...\n")    #Eevee cannot learn rest more than once since it will just add rest to the list again
            road()  #Loops back to user on the road
        
        elif "rest" not in pkmn133:   #Checks if rest not already learned
            hm_choice = input(f"Would you like to teach {eevee} Rest? (yes/no): ")  #User input for option to teach Eevee Rest
            if hm_choice == "yes":
                pkmn133.append("rest")  #List method that adds item ("rest")
                print(f"\n{eevee} learned Rest!\n")
                road()
                
            elif hm_choice =="no":
                print(f"\n{eevee} did not learn Rest...\n")
                road()

def check_eevee():   #Function for checking eevee's profile
    eevee_moves = (str(pkmn133).replace("[","").replace("]", "").replace("'",""))   #List method that replaces [, ], and ' when list (pkmn133 - eevees moveset) is printed
    print(f"\nChecking {eevee}...\n")  
    print(f"{eevee} │ {eevee_gender} │ Lv. 13")   #Eevees name, gender, level
    print("Dex No. 133 │ Species: Eevee │ Type: Normal │ Evolution Pokemon")  #Pokedex number entry, pokemon name, species type, species name
    print(f"HP: {eeveehp}\nMoves: {eevee_moves}")  #Eevee's current hp and moveset
    print("Base Stats: Attack - Good │ Defense - Good │ Speed - Best\n")   #Eevee's stats. Attack/Defense is the same as every other opponent (all moves do the same damage/all opponents take the same damage)
    road()
    
def road():    #Function for user choice on the road
    road_choice = input(f"Where will {username} go/What will {username} do?(pokemon center, grass, party, inventory): ")  #User input for choice: enter pokemon center, enter grass, check party -> check eevee, check inventory
    #Series of conditionals for user choice for where to go/what to do next
    if road_choice == "pokemon center":
        pkmn_center()   #Calls function for entering the pokemon center
        
    elif road_choice == "grass":
        if eeveehp == 0:   #Checks if Eevee's dead, which you cannot go in the grass and fight pokemon since Eevee is the only pokemon you fight with
            print (f"{eevee} is unable to battle! Heal at the Pokemon Center.")
            road()
            
        else:  #If Eevee is still alive (HP above 0)
            tall_grass()
            
    elif road_choice == "party":   
        print("\nChecking Pokèmon party...")
        print(f"POKÈMON PARTY:",(str(pkmn_pty).replace("[","").replace("]", "").replace("'","")),"\n")    #String method (changes list to string when printed) that's the same for all the lists
        eevee_check = input(f"Would you like to check {eevee}? (yes/no): ")   #User input for checking Eevee's profile
        if eevee_check == "yes":
            check_eevee()
            
        elif eevee_check == "no":
            road()
            
    elif road_choice == "inventory":
        print(f"\nChecking {username}'s inventory...")
        print("INVENTORY:",(str(inventory).replace("{","").replace("}", "").replace("'","")),"\n")   #Line 377 ditto
        road()
        
    else:  #Another error message
        print("Huh? Say that again? (type your answer exactly as the choices)\n") 
        road()

#GAME INTRODUCTION (Start of program, setting up values for variables) --------------------------------------------------------------------------------
print('PROF. OAK: "Welcome to Kanto, new trainer! I am Professor Oak."')
username = input('PROF. OAK: "What is your name?": ').title()  #String method, titles the input

print('\nPROF. OAK: "Take this Eevee as your starter Pokèmon."')
eevee = input('PROF. OAK: "What would you like to name your Eevee?": ').title()  #Line 396 ditto
pkmn_pty.append(eevee)  #List method, adds item (eevee) to list (pkmn_pty - party)
gender_chance = random.randint(1, 2)   #Gender of Eevee is declared at start of program by random integer from 1-2
if gender_chance == 1:
    eevee_gender = "Male"
elif gender_chance == 2:
    eevee_gender = "Female"
print(f"{eevee} has been added to the party!")

print('\nPROF. OAK: "And take these Pokèballs for your journey!"')
inventory["Pokèballs"]=5   #Adds key (Pokeballs) with value (quantity of 5) to dictionary (inventory)
print(f"5 Pokeballs have been added to {username}'s inventory!")
print('\nPROF. OAK: "Oh, and don\'t forget your Pokèdex!"')
print(f"{username} obtained a Pokèdex!")
print(f"\n{username} and {eevee} leave Professor Oak's lab to start their journey on the road.\n")
road()
