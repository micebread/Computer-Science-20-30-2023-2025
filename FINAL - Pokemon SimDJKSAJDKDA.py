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
catch_chance = random.randint(1, 2)
wilds = ["Pidgey", "Rattata", "Caterpie"]
wild_pkmn = random.choice(wilds)
pkmn016 = ["Tackle", "Quick Attack"]
pidg_moves = random.choice(pkmn016)
pkmn010 = ["Tackle", "String Shot"]
cate_moves = random.choice(pkmn010)
pkmn019 = ["Tackle", "Tail Whip"]
ratt_moves = random.choice(pkmn019)


def PIDG_BTL():
    def battle_choices():
        batt_choice = input("What will {username} do? ")
        if batt_choice == "inventory":
            print (user_inv)
            use_ball = input("Use Pokeball? (y/n): ")
            if use_ball == "y":
                print(f"{username} used a pokeball on Pidgey!")
                if catch_chance == 1:
                    print("Pidgey has been caught!")
                    print("Pidgey has been added to the party.")
                    Pidgey = input("What would you like to name your Pidgey?: ")
                    pkmn_pty.append(Pidgey)
                elif catch_chance == 2:
                    print("Pidgey got out of the ball!")
                    battle_choices()
            elif use_ball == "n":
                battle_choices()
        def pidg_turn():
            print (f"\nPidgey used {pidg_moves}!")
            if pidg_moves == "Tackle":
                ((eeveehp) - 5)
                print(f"{eevee} HP: {eeveehp}")
            elif pidg_moves == "Quick Attack":
                ((eeveehp) - 3)
            battle_choices()
        print(f"Pidgey HP: {pidgeyhp}    {eevee} HP: {eeveehp}")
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

