#Prog: Pokemon Simulator
#Name: Cyberlit Silva
#Date: June 19, 2024
#Desc: Simulate a pokemon battle and more!!!!!!

#NOTES 4 MR BARON: - I couldnt figure out switching between pokemon, so for now its just collecting pokemon because theres no adding/removing pokemon in the party

#CYBERLIT NOTES: - do comments! (left off at line 56
#Imports the random module
import random

# BASE VARIABLES -----------------------------------------------
#Pokemon HP:
eeveehp = 25
rattatahp = 20
pidgeyhp = 20
caterpiehp = 15

#Inventories:
pkmn_pty = []
pkmn_box1 = []
inventory = {}

#Pokemon you can encounter
wilds = ["Pidgey", "Rattata", "Caterpie"]
#Each of the Pokemon's movesets:
pkmn133 = ["tackle", "quick attack"]  #Eevee moveset
pkmn016 = ["Tackle", "Gust"]  #Pidgey moveset
pkmn010 = ["Tackle", "String Shot"]  #Caterpie moveset
pkmn019 = ["Tackle", "Tail Whip"]  #Rattata moveset


#Function for the battle sequence
def PKMN_BTL():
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
 

#ROAD CHOICES/PLACES -------------------------------------------------
def pkmn_center():  #Function for introduction when user enters the pokemon center
    print(f"\n{username} enters the Pokèmon Center...\n")
    print('NURSE JOY: "Welcome to the Pokèmon Center!"')
    center_choices()
    
def center_choices():   #Function for what user does in the pokecenter
    center_choice = input(f"What will {username} to do? (heal, box, shop, leave): ")   #User choices for choices in pokecenter
    def shopping():    #Function for user entering the shop in pokecenter
            shop_choice = input('SHOPKEEPER: "What would you like to buy?"(pokeballs, potions, leave): ')
            if shop_choice == "pokeballs":
                if inventory["Pokèballs"] == 5:
                    print('\nSHOPKEEPER: "Sorry, the maximum Pokèballs you can have is 5."\n')
                    center_choices()
                    
                elif inventory["Pokèballs"] < 5:
                    inventory["Pokèballs"] = 5
                    print(f"\n{username} replenished their Pokèballs. (5 Pokèballs)\n")
                    print('SHOPKEEPER: "Thank you for shopping! We hope to see you again!"\n')
                    center_choices()
                    
            elif shop_choice == "potions":
                
                if "Potions" not in inventory:
                    inventory["Potions"] = 5
                    print(f"\n{username} has obtained 5 potions!\n")
                    print('SHOPKEEPER: "Thank you for shopping! We hope to see you again!"\n')
                    center_choices()
                    
                else:
                    if inventory["Potions"] == 5:
                        print('SHOPKEEPER: "Sorry, the maximum potions you can have is 5."\n')
                        center_choices()
                    elif inventory["Potions"] < 5:
                        print(f"\n{username} replenished their potions.")
                        center_choices()
                        
            elif shop_choice == "leave":
                print('\nSHOPKEEPER: "Goodbye!"')
                center_choices()
                
            else:
                print('\nSHOPKEEPER: "What was that?"')
                shopping()
    if center_choice == "heal":
        nurse_joy()
    elif center_choice == "box":
        print(f"\n{username} boots up the PC...")
        print(f"BOX 1:",(str(pkmn_box1).replace("[","").replace("]", "").replace("'","")),"\n")
        center_choices()
    
    elif center_choice == "shop":
        print(f"\n{username} walks up to the shop counter...\n")
        print('SHOPKEEPER: "Hello!"\n')
        shopping()
                
    elif center_choice == "leave":
        print(f"\n{username} leaves the Pokèmon Center...")
        road()
    
    else:
        print("Say that again?")
        center_choices()
        
def nurse_joy():
    heal_choice = input('\nNURSE JOY: "Would you like me to heal your Pokèmon?"(yes/no): ')
    if heal_choice == "yes":
        global eeveehp
        if eeveehp == 25:
            print('NURSE JOY: "Oh! Your Eevee is already at full health."\n')
            center_choices()
        else:
            eeveehp = 25
            print(f"\n{eevee}'s health has been restored to {eeveehp} hp.\n")
            print('NURSE JOY: "We hope to see you again!"\n')
            center_choices()
        
    elif heal_choice == "no":
        print('NURSE JOY: "Oh, alright. We hope to see you again!"\n')
        center_choices()
        
    else:
        print('NURSE JOY: "I\'m sorry what was that?"')
        nurse_joy()
    
def tall_grass():
    global wild_pkmn, pkmn_hp, move_1, move_2, moves_list
    wild_pkmn = random.choice(wilds)
    if wild_pkmn == "Pidgey":
        pkmn_hp = pidgeyhp
        move_1 = pkmn016[0]
        move_2 = pkmn016[1]
    elif wild_pkmn == "Rattata":
        pkmn_hp = rattatahp
        move_1 = pkmn019[0]
        move_2 = pkmn019[1]
    elif wild_pkmn == "Caterpie":
        pkmn_hp = caterpiehp
        move_1 = pkmn010[0]
        move_2 = pkmn010[1]
    moves_list = [move_1, move_2]
    encounter_chance = random.randint(1, 10)
    
    print(f"\n{username} walks through the grass...\n")
    if encounter_chance == 1 or encounter_chance == 2 or encounter_chance == 3 or encounter_chance == 4 or encounter_chance ==5:
        print("Nothing appeared...\n")
        road()
    elif encounter_chance == 6 or encounter_chance == 7 or encounter_chance == 8 or encounter_chance == 9:
        BTL_START()
    elif encounter_chance == 10:
        print(f"\n{username} found an HM (Rest)!")
        if "rest" in pkmn133:
            print(f"\n{eevee} already learned Rest...\n")
            road()
        elif "rest" not in pkmn133:
            hm_choice = input(f"Would you like to teach {eevee} Rest? (yes/no): ")
            if hm_choice == "yes":
                pkmn133.append("rest")
                print(f"\n{eevee} learned Rest!\n")
                road()
                
            elif hm_choice =="no":
                print(f"\n{eevee} did not learn Rest...\n")
                road()
def BTL_START():
    print(f"A wild {wild_pkmn} has appeared!\n")
    PKMN_BTL()

def check_eevee():
    eevee_moves = (str(pkmn133).replace("[","").replace("]", "").replace("'",""))
    print(f"\nChecking {eevee}...\n")
    print(f"{eevee} │ {eevee_gender} │ Lv. 13")
    print("Dex No. 133 │ Species: Eevee │ Type: Normal │ Evolution Pokemon")
    print(f"HP: {eeveehp}\nMoves: {eevee_moves}")
    print("Base Stats: Attack - Good │ Defense - Good │ Speed - Best\n")
    road()
    
def road():
    road_choice = input(f"Where will {username} go/What will {username} do?(pokemon center, grass, party, inventory): ")
    if road_choice == "pokemon center":
        pkmn_center()
    elif road_choice == "grass":
        if eeveehp == 0:
            print (f"{eevee} is unable to battle! Heal at the Pokemon Center.")
            road()
        else:
            tall_grass()
    elif road_choice == "party":
        print("\nChecking Pokèmon party...")
        print(f"POKÈMON PARTY:",(str(pkmn_pty).replace("[","").replace("]", "").replace("'","")),"\n")
        eevee_check = input(f"Would you like to check {eevee}? (yes/no): ")
        if eevee_check == "yes":
            check_eevee()
        elif eevee_check == "no":
            road()
    elif road_choice == "inventory":
        print(f"\nChecking {username}'s inventory...")
        print("INVENTORY:",(str(inventory).replace("{","").replace("}", "").replace("'","")),"\n")
        road()
    else:
        print("Huh? Say that again? (type your answer exactly as the choices)\n")
        road()

#GAME INTRODUCTION:
print('PROF. OAK: "Welcome to Kanto, new trainer! I am Professor Oak."')
username = input('PROF. OAK: "What is your name?": ').title()

print('\nPROF. OAK: "Take this Eevee as your starter Pokèmon."')
eevee = input('PROF. OAK: "What would you like to name your Eevee?": ').title()
pkmn_pty.append(eevee)
gender_chance = random.randint(1, 2)
if gender_chance == 1:
    eevee_gender = "Male"
elif gender_chance == 2:
    eevee_gender = "Female"
print(f"{eevee} has been added to the party!")
print('\nPROF. OAK: "And take these Pokèballs for your journey!"')
inventory["Pokèballs"]=5
print(f"5 Pokeballs have been added to {username}'s inventory!")
print('\nPROF. OAK: "Oh, and don\'t forget your Pokèdex!"')
print(f"{username} obtained a Pokèdex!")
print(f"\n{username} and {eevee} leave Professor Oak's lab to start their journey on the road.\n")
road()
