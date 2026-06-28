#Prog: Pokemon Simulator
#Name: Cyberlit Silva
#Date: June , 2024
#Desc: Simulate a pokemon battle


#NOTES:
#SIMPLIFY BATTLE INTO ONE FUNCTION SO THERES LESS REPEATED CODE
#ADD SOMETHING FROM PREVIOUS LESSONS? SOMETHIG THATS NOT CONDITOALS AND FUNCTIOSN
#ADD SHOP IN POKEMON CENTER
#MAKE INVENTORY INTO A DICTIONARY, SO WEHN THERES 0 POKEBALLS, POKEBALLS ARE REMOVED FROM DICTIONARY.
#WHEN USER BUYS POKEBALLS FROM SHOP,. ADD POKEBALLS TO INVENTORY
#DONT FORGET TO CHANGE ALL THE POKEBALLS INTO THE VARIABLE FOR THE BATTLE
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
pokeballs = 5
wilds = ["Pidgey", "Rattata", "Caterpie"]
pkmn133 = ["Tackle", "Quick Attack"]
pkmn016 = ["Tackle", "Gust"]
pkmn010 = ["Tackle", "String Shot"]
pkmn019 = ["Tackle", "Tail Whip"]


def PIDG_BTL():
    def battle_choices():
        print(f"\nPidgey HP: {pidgeyhp}    {eevee} HP: {eeveehp}")
        batt_choice = input(f"What will {username} do? (fight, inventory, run): ")
            
        def pidg_turn():
            pidg_moves = random.choice(pkmn016)
            print("\nIt's Pidgey's turn!")
            if pidg_moves == "Tackle":
                print("Pidgey used Tackle!")
                print(f"It did 5 damage to {eevee}!\n")
                global eeveehp
                eeveehp -= 5
                battle_choices()
                
            elif pidg_moves == "Gust":
                print("Pidgey used Gust!")
                print(f"It did 3 damage to {eevee}!\n")
                eeveehp -= 3
                battle_choices()
                
        def eevee_turn():
            eevee_fight = input(f"What will {eevee} do? {pkmn133}: ")
            if eevee_fight == "tackle":
                print(f"\n{eevee} used Tackle!")
                print("It did 5 damage to Pidgey.")
                global pidgeyhp
                pidgeyhp -= 5
                if batt_choice == "fight":
                    pidg_turn()
                else:
                    battle_choices()
    
            elif eevee_fight == "quick attack":
                print(f"\n{eevee} used Quick Attack!")
                print("It did 3 damage to Pidgey.")
                pidgeyhp -= 3
                if batt_choice == "fight":
                    pidg_turn()
                else:
                    battle_choices()
            else:
                print("Huh? Say that again?")
                eevee_turn()
                
        if batt_choice == "inventory":
            catch_chance = random.randint(1, 2)
            print(f"INVENTORY: {user_inv}")
            use_ball = input("Use Pokeball? (y/n): ")
            if use_ball == "y":
                print(f"\n{username} used a pokeball on Pidgey!")
                if catch_chance == 1:
                    print(".\n.\n.")
                    print("Pidgey has been caught!")
                    Pidgey = input("What would you like to name your Pidgey?: ")
                    print(f"{Pidgey} has been added to Box 1.")
                    pkmn_box1.append(Pidgey)
                    print(f"{username} walks out of the grass.")
                    road()
                elif catch_chance == 2:
                    print(".\n.\n.")
                    print("Pidgey got out of the ball!")
                    pidg_turn()
                    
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
    
def RAT_BTL():
    def battle_choices():
        print(f"\nRattata HP: {rattatahp}    {eevee} HP: {rattatahp}")
        batt_choice = input(f"What will {username} do? (fight, inventory, run): ")
        
        if eeveehp == 0:
            print(f"\n{eevee} fainted!")
            print(f"\n{username} blacked out...")
            pkmn_center()
        
        elif rattatahp == 0:
            print("\nThe Rattata fainted!")
            print(f"\n{username} won the battle!")
            print(f"\n{username} walks out of the grass...")
            road()
            
        def ratt_turn():
            ratt_moves = random.choice(pkmn019)
            print("\nIt's Rattata's turn!")
            if ratt_moves == "Tackle":
                print("Rattata used Tackle!")
                print(f"It did 5 damage to {eevee}!\n")
                global eeveehp
                eeveehp -= 5
                battle_choices()
                
            elif ratt_moves == "Tail Whip":
                print("Rattata used Tail Whip!")
                print(f"It did 3 damage to {eevee}!\n")
                eeveehp -= 3
                battle_choices()
                
        def eevee_turn():
            eevee_fight = input(f"What will {eevee} do? {pkmn133}: ")
            if eevee_fight == "tackle":
                print(f"\n{eevee} used Tackle!")
                print("It did 5 damage to Rattata.")
                global pidgeyhp
                rattatahp -= 5
                if batt_choice == "fight":
                    ratt_turn()
                else:
                    battle_choices()
    
            elif eevee_fight == "quick attack":
                print(f"\n{eevee} used Quick Attack!")
                print("It did 3 damage to Rattata.")
                rattatahp -= 3
                if batt_choice == "fight":
                    ratt_turn()
                else:
                    battle_choices()
            else:
                print("Huh? Say that again?")
                eevee_turn()
                
        if batt_choice == "inventory":
            catch_chance = random.randint(1, 2)
            print(f"INVENTORY: {user_inv}")
            use_ball = input("Use Pokeball? (y/n): ")
            if use_ball == "y":
                print(f"\n{username} used a pokèball on Rattata!")
                if catch_chance == 1:
                    print(".\n.\n.")
                    print("Rattata has been caught!")
                    Rattata = input("What would you like to name your Rattata?: ")
                    print(f"{Rattata} has been added to Box 1.")
                    pkmn_box1.append(Rattata)
                    print(f"{username} walks out of the grass.")
                    road()
                    
                elif catch_chance == 2:
                    print(".\n.\n.")
                    print("Rattata got out of the ball!")
                    ratt_turn()
                    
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
    
def CATE_BTL():
    def battle_choices():
        print(f"\nCaterpie HP: {caterpiehp}    {eevee} HP: {eeveehp}")
        batt_choice = input(f"What will {username} do? (fight, inventory, run): ")
        
        if eeveehp == 0:
            print(f"\n{eevee} fainted!")
            print(f"\n{username} blacked out...")
            pkmn_center()
        
        elif caterpiehp == 0:
            print("\nThe Caterpie fainted!")
            print(f"\n{username} won the battle!")
            print(f"\n{username} walks out of the grass...")
            road()
            
        def  cate_turn():
            cate_moves = random.choice(pkmn010)
            print("\nIt's Caterpie's turn!")
            if cate_moves == "Tackle":
                print("Caterpie used Tackle!")
                print(f"It did 5 damage to {eevee}!\n")
                global eeveehp
                eeveehp -= 5
                battle_choices()
                
            elif cate_moves == "String Shot":
                print("Caterpie used String Shot!")
                print(f"It did 3 damage to {eevee}!\n")
                eeveehp -= 3
                battle_choices()
                
        def eevee_turn():
            eevee_fight = input(f"What will {eevee} do? {pkmn133}: ")
            if eevee_fight == "tackle":
                print(f"\n{eevee} used Tackle!")
                print("It did 5 damage to Caterpie.")
                global caterpiehp
                caterpiehp -= 5
                
                if batt_choice == "fight":
                    cate_turn()
                else:
                    battle_choices()
    
            elif eevee_fight == "quick attack":
                print(f"\n{eevee} used Quick Attack!")
                print("It did 3 damage to Caterpie.")
                caterpiehp -= 3
                if batt_choice == "fight":
                    cate_turn()
                else:
                    battle_choices()
            else:
                print("Huh? Say that again?")
                eevee_turn()
                
        if batt_choice == "inventory":
            catch_chance = random.randint(1, 2)
            print(f"INVENTORY: {user_inv}")
            use_ball = input("Use Pokebèll? (y/n): ")
            if use_ball == "y":
                print(f"\n{username} used a pokèball on Caterpie!")
                if catch_chance == 1:
                    print(".\n.\n.")
                    print("Caterpie has been caught!")
                    Caterpie = input("What would you like to name your Caterpie?: ")
                    print(f"{Caterpie} has been added to Box 1.")
                    pkmn_box1.append(Caterpie)
                    print(f"{username} walks out of the grass.")
                    road()
                    
                elif catch_chance == 2:
                    print(".\n.\n.")
                    print("Caterpie got out of the ball!")
                    cate_turn()
                    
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

def RAT_BTL():
    def battle_choices():
        print(f"\nPidgey HP: {pidgeyhp}    {eevee} HP: {eeveehp}")
        batt_choice = input(f"What will {username} do? (fight, inventory, run): ")
        
        def pidg_turn():
            pidg_moves = random.choice(pkmn016)
            print("\nIt's Pidgey's turn!")
            if pidg_moves == "Tackle":
                print("Pidgey used Tackle!")
                print(f"It did 5 damage to {eevee}!\n")
                global eeveehp
                eeveehp -= 5
                battle_choices()
                
            elif pidg_moves == "Gust":
                print("Pidgey used Gust!")
                print(f"It did 3 damage to {eevee}!\n")
                eeveehp -= 3
                battle_choices()
                
        def eevee_turn():
            eevee_fight = input(f"What will {eevee} do? {pkmn133}: ")
            if eevee_fight == "tackle":
                print(f"\n{eevee} used Tackle!")
                print("It did 5 damage to Pidgey.")
                global pidgeyhp
                pidgeyhp -= 5
                if batt_choice == "fight":
                    pidg_turn()
                else:
                    battle_choices()
    
            elif eevee_fight == "quick attack":
                print(f"\n{eevee} used Quick Attack!")
                print("It did 3 damage to Pidgey.")
                pidgeyhp -= 3
                if batt_choice == "fight":
                    pidg_turn()
                else:
                    battle_choices()
            else:
                print("Huh? Say that again?")
                eevee_turn()
                
        if batt_choice == "inventory":
            catch_chance = random.randint(1, 2)
            print(f"INVENTORY: {user_inv}")
            use_ball = input("Use Pokeball? (y/n): ")
            if use_ball == "y":
                print(f"\n{username} used a pokèball on Pidgey!")
                if catch_chance == 1:
                    print(".\n.\n.")
                    print("Pidgey has been caught!")
                    Pidgey = input("What would you like to name your Pidgey?: ")
                    print(f"{Pidgey} has been added to the party.")
                    pkmn_pty.append(Pidgey)
                    print(f"{username} walks out of the grass.")
                    road()
                elif catch_chance == 2:
                    print(".\n.\n.")
                    print("Pidgey got out of the ball!")
                    pidg_turn()
                    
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
    encounter_chance = random.randint(1, 2)
    print(f"{username} walks through the grass.")
    if encounter_chance == 1:
        print("Nothing appeared...\n")
        road()
    elif encounter_chance == 2:
        BTL_START()
        
def BTL_START():
    wild_pkmn = random.choice(wilds)
    print(f"A wild {wild_pkmn} has appeared!\n")
    if wild_pkmn == "Pidgey":
        PIDG_BTL()
    elif wild_pkmn == "Caterpie":
        CATE_BTL()
    elif wild_pkmn == "Rattata":
        RAT_BTL()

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
print("5 Pokeballs have been added to your inventory!")

print(f"\n{username} and {eevee} leave Professor Oak's lab to start their journey on the road.\n")
road()

