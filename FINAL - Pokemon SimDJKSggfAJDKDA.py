#Prog: Pokemon Simulator
#Name: Cyberlit Silva
#Date: June , 2024
#Desc: Simulate a pokemon battle

import random
import turtle

eeveehp = 25
pidgeyhp = 20
caterpiehp = 15
rattatahp = 20
pkmn_pty = []
user_inv = {"Pokeballs":5}
wilds = ["Pidgey", "Rattata", "Caterpie"]
wild_pkmn = random.choice(wilds)
pkmn133 = ["Tackle", "Quick Attack"]
pkmn016 = ["Tackle", "Gust"]
pkmn010 = ["Tackle", "String Shot"]
cate_moves = random.choice(pkmn010)
pkmn019 = ["Tackle", "Tail Whip"]
ratt_moves = random.choice(pkmn019)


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
                (eeveehp == eeveehp - 5)
                battle_choices()
                
            elif pidg_moves == "Gust":
                print("Pidgey used Gust!")
                print(f"It did 3 damage to {eevee}!\n")
                battle_choices()
                
        def eevee_turn():
            eevee_fight = input(f"What will {eevee} do? {pkmn133}: ")
            if eevee_fight == "tackle":
                print(f"\n{eevee} used Tackle!")
                print("It did 5 damage to Pidgey.")
                (pidgeyhp == pidgeyhp - 5)
                if batt_choice == "fight":
                    pidg_turn()
                else:
                    battle_choices()
    
            elif eevee_fight == "quick attack":
                print(f"\n{eevee} used Quick Attack!")
                print("It did 3 damage to Pidgey.")
                (pidgeyhp == pidgeyhp - 3)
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
    
def eevee_stats():
    print(f"Name: {eevee}")

def pkmn_center():
    print(f"\n{username} enters the Pokèmon Center and approaches the front desk...")
    print('NURSE JOY: "Welcome to the Pokèmon Center!"')
    nurse_joy()
    
def nurse_joy():
    #add function for turtle that drew nurse joy
    heal_choice = input('\nNURSE JOY: "Would you like me to heal your pokemon?"(yes/no): ')
    if heal_choice == "yes":
        eevee_hp = 25
        print(f"{eevee}'s health has been restored to {eevee_hp} hp.")
        print('NURSE JOY: "All of your Pokemons health has been restored."\nNURSE JOY: "We hope to see you again!"\n')
        road()
    elif heal_choice == "no":
        print('NURSE JOY: "Oh, alright. We hope to see you again!"\n')
        road()
    else:
        print('NURSE JOY: "Come again?"')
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
    print(f"A wild {wild_pkmn} has appeared!\n")
    if wild_pkmn == "Pidgey":
        PIDG_BTL()
    elif wild_pkmn == "Caterpie":
        PIDG_BTL()
    elif wild_pkmn == "Rattata":
        PIDG_BTL()

def road():
    road_choice = input(f"Where will {username} go/What will {username} do?(pokemoncenter, grass, party, inventory): ")
    if road_choice == "center":
        pkmn_center()
    elif road_choice == "grass":
        tall_grass()
    elif road_choice == "party":
        print("Checking Pokèmon party...")
        print(f"POKEMON PARTY: {pkmn_pty}\n")
        road()
    elif road_choice == "inventory":
        print(f"Checking {username}'s inventory...")
        print(f"INVENTORY: {user_inv}\n")
        road()
    else:
        print("Huh? Say that again? (type your answer exactly as the choices)\n")
        road()

#GAME INTRODUCTION:
print("PROF. OAK: Welcome to Kanto, new trainer! I am Professor Oak.")
username = input("What is your name?: ").title()

print("\nPROF. OAK: Take this Eevee as your starter Pokèmon.")
eevee = input("PROF. OAK: What would you like to name your Eevee?: ").title()
pkmn_pty.append(eevee)
print(f"{eevee} has been added to the party!")

print(f"\n{username} and {eevee} leave Professor Oak's lab to start their journey on the road.\n")
road()

