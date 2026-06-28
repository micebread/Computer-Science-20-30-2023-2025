import random
eevee = "Eve"
username = "Red"
eeveehp = 25
rattatahp = 20
pidgeyhp = 20
caterpiehp = 15
pkmn_pty = []
pkmn_box1 = []
inventory = {"Pokèballs":5}
pokeballs = 5
wilds = ["Pidgey", "Rattata", "Caterpie"]
pkmn133 = ["Tackle", "Quick Attack"]
pkmn016 = ["Tackle", "Gust"]
pkmn010 = ["Tackle", "String Shot"]
pkmn019 = ["Tackle", "Tail Whip"]
tm = "Rest"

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
        
PKMN_BTL()