#Prog: Pokemon Simulator
#Name: Cyberlit Silva
#Date: June , 2024
#Desc: Simulate a pokemon battle


#THINGS TO DO:
#ADD SHOP IN CENTER
#1. CHANGE CATCHING SEQUENCE INTO ONE FUNCTION.
#ADD SOMETHING FROM PREVIOUS LESSONS? SOMETHIG THATS NOT CONDITOALS AND FUNCTIOSN
#ADD SHOP IN POKEMON CENTER
#MAKE FAINTING AT THE START OF BATTLE FUNCTION
#DEFINE POKEMON HPS AT START OF BATTLE
#ALLOW POKEMON COPIES (CHANGE VARIABLE FOR WHEN THEY GET CAUGHT AND PUT IN BOX
#ADD ONE MORE ATTACK TO EACH POKEMON

# TO CONSIDER:
# ADD A CHANCE OF ENCOUNTERNG A TRAINER
# ADD TURTLE DRAWINGS
#ADD A CHANCE OF FINDING A HTM IN THE GRASS.
# ALLOW USER TO PUT POKEMON INTO PARTY AND SWITC BETWEEN THEM

import random

eeveehp = 25
rattatahp = 20
pidgeyhp = 20
caterpiehp = 15
pkmn_pty = []
pkmn_box1 = []
inventory = {}
pokeballs = 5
wilds = ["Pidgey", "Rattata", "Caterpie"]
pkmn133 = ["Tackle", "Quick Attack"]
pkmn016 = ["Tackle", "Gust"]
pkmn010 = ["Tackle", "String Shot"]
pkmn019 = ["Tackle", "Tail Whip"]
tm = "Rest"

    
def PKMN_BTL():
    def battle_choices():
        print(f"\n{wild_pkmn} HP: {pkmn_hp}    {eevee} HP: {eeveehp}")
        if eeveehp == 0:
            print(f"\n{eevee} fainted!")
            print(f"\n{username} blacked out...")
        
        elif pidgeyhp == 0:
            print("\nThe Pidgey fainted!")
            print(f"\n{username} won the battle!")
            print(f"\n{username} walks out of the grass...")
        
        batt_choice = input(f"What will {username} do? (fight, inventory, run): ")
            
        def pkmn_turn():
            pkmn_move = random.choice(moves_list)
            print(f"\nIt's {wild_pkmn}'s  turn!")
            if pkmn_move == move_1:
                print(f"{wild_pkmn} used {move_1}")
                print(f"It did 5 damage to {eevee}!\n")
                global eeveehp
                eeveehp -= 5
                battle_choices()
                
            elif pkmn_move == move_2:
                print(f"{wild_pkmn} used {move_2}")
                print(f"It did 3 damage to {eevee}!\n")
                eeveehp -= 3
                battle_choices()
                
        def eevee_turn():
            global pkmn
            eevee_fight = input(f"What will {eevee} do? {pkmn133}: ")
            if eevee_fight == "tackle":
                print(f"\n{eevee} used Tackle!")
                print(f"It did 5 damage to {wild_pkmn}.")
                global pkmn_hp
                pkmn_hp -= 5
                if batt_choice == "fight":
                    pkmn_turn()
                else:
                    battle_choices()
    
            elif eevee_fight == "quick attack":
                print(f"\n{eevee} used Quick Attack!")
                print(f"It did 3 damage to {wild_pkmn}.")
                pkmn_hp -= 3
                if batt_choice == "fight":
                    pkmn_turn()
                else:
                    battle_choices()
            else:
                print("Huh? Say that again?")
                eevee_turn()
                
        if batt_choice == "inventory":
            catch_chance = random.randint(1, 2)
            print(f"\nINVENTORY: {inventory}")
            use_ball = input("Use Pokeball? (y/n): ")
            if use_ball == "y":
                if inventory["Pokèballs"] == 0:
                    print(f"\n{username} doesn't have any more Pokèballs!\n")
                    battle_choices()
                
                else:
                    print(f"\n{username} used a pokeball on {wild_pkmn}!")
                    inventory["Pokèballs"] -= 1
                    if catch_chance == 1:
                        print(".\n.\n.")
                        print(f"{wild_pkmn} has been caught!")
                        caught_pkmn = input(f"What would you like to name your {wild_pkmn}?: ")
                        print(f"{caught_pkmn} has been added to Box 1.")
                        pkmn_box1.append(caught_pkmn)
                        print(f"{username} walks out of the grass.")
                        road()
                    elif catch_chance == 2:
                        print(".\n.\n.")
                        print(f"{wild_pkmn} got out of the ball!")
                        pkmn_turn()
                    
            elif use_ball == "n":
                battle_choices()
        elif batt_choice == "fight":
            eevee_turn()
        elif batt_choice == "run":
            print(f"\n{username} successfully escaped the battle!")
            print(f"\n{username} walks out of the grass.")
            road()
        else:
            print("Huh?")
            battle_choices()
    battle_choices()
 

def pkmn_center():
    print(f"\n{username} enters the Pokèmon Center...")
    print('NURSE JOY: "Welcome to the Pokèmon Center!"')
    center_choices()
    
def center_choices():
    global center_choice
    center_choice = input(f"What will {username} to do? (Heal, Box, Leave): ").title()
    if center_choice == "Heal":
        nurse_joy()
    elif center_choice == "Box":
        print(f"\n{username} boots up the pc...")
        print(f"BOX 1: {pkmn_box1}\n")
        center_choices()
            
    elif center_choice == "Leave":
        print(f"\n{username} leaves the Pokèmon Center...")
        road()
    
    else:
        print("Say that again?")
        center_choices()
        
def nurse_joy():
    heal_choice = input('\nNURSE JOY: "Would you like me to heal your Pokèmon?"(yes/no): ')
    if heal_choice == "yes":
        if eeveehp == 25:
            print('NURSE JOY: "Oh! Your Eevee is already at full health.\n"')
            center_choices()
        else:
            eevee_hp = 25
            print(f"{eevee}'s health has been restored to {eevee_hp} hp.")
            print('NURSE JOY: "We hope to see you again!"')
            center_choices()
        
    elif heal_choice == "no":
        print('NURSE JOY: "Oh, alright. We hope to see you again!"\n')
        center_choices()
        
    else:
        print('NURSE JOY: "I\'m sorry what was that?"')
        nurse_joy()
    
def tall_grass():
    global wild_pkmn
    global pkmn_hp
    global move_1
    global move_2
    global moves_list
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
    encounter_chance = random.randint(1, 2)
    print(f"{username} walks through the grass.")
    if encounter_chance == 1:
        print("Nothing appeared...\n")
        road()
    elif encounter_chance == 2:
        BTL_START()
        
def BTL_START():
#     wild_pkmn = random.choice(wilds)
#     if wild_pkmn == "Pidgey":
#         pkmn_hp = pidgeyhp
#         move_1 = pkmn016[0]
#         move_2 = pkmn016[1]
#     elif wild_pkmn == "Rattata":
#         pkmn_hp = rattatahp
#         move_1 = pkmn019[0]
#         move_2 = pkmn019[1]
#     elif wild_pkmn == "Caterpie":
#         pkmn_hp = caterpiehp
#         move_1 = pkmn010[0]
#         move_2 = pkmn010[1]
#     moves_list = [move_1, move_2]
    print(f"A wild {wild_pkmn} has appeared!\n")
    PKMN_BTL()
    
def road():
    road_choice = input(f"Where will {username} go/What will {username} do?(Pokemon Center, Grass, Party, Inventory): ").title()
    if road_choice == "Pokemon Center":
        pkmn_center()
    elif road_choice == "Grass":
        if eeveehp == 0:
            print (f"{eevee} is unable to battle! Heal at the Pokemon Center.")
            road()
        else:
            tall_grass()
    elif road_choice == "Party":
        print("\nChecking Pokèmon party...")
        print(f"POKÈMON PARTY: {pkmn_pty}\n")
        road()
    elif road_choice == "Inventory":
        print(f"\nChecking {username}'s inventory...")
        print(f"INVENTORY: Pokèballs = {pokeballs}")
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
print(f"{eevee} has been added to the party!")
print('\nPROF. OAK: "And take these Pokèballs for your journey!"')
inventory["Pokèballs"]=5
print("5 Pokeballs have been added to your inventory!")

print(f"\n{username} and {eevee} leave Professor Oak's lab to start their journey on the road.\n")
road()

