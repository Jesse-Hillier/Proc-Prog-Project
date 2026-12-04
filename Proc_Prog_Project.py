import random
import sys
import pickle
from turtle import Vec2D


PLAYER_NAME = "USERNAME"
PLAYER_HEALTH = 100
PLAYER_GOLD = 0
PLAYER_INVENTORY = [] #holds strings

ROOMS_EXPLORED = 0
ROOMS_TO_EXPLORE = 10 #how many rooms the player has to complete to finish the run.


#used to get an action within a certain range, typically for menus.
def get_action(max_index):
    command = 0
    while True:
        try:
            command = int(input("Enter action #:"))
            if command > max_index or command < 1:
                print("No action connected to this value.\n")
                continue
            break
        except ValueError:
            print("Please enter a valid integer.\n")
            continue
    return command

#when a new run is starting, we need to make sure all vars are reset
def initialize_info():
    global PLAYER_NAME, PLAYER_HEALTH, PLAYER_GOLD, PLAYER_INVENTORY, ROOMS_EXPLORED, ROOMS_TO_EXPLORE

    PLAYER_NAME = input("Enter username:")
    PLAYER_HEALTH = 100
    PLAYER_GOLD = 0
    PLAYER_INVENTORY = []

    ROOMS_EXPLORED = 0
    ROOMS_TO_EXPLORE = 10

def save_game():
    global PLAYER_NAME, PLAYER_HEALTH, PLAYER_GOLD, PLAYER_INVENTORY, ROOMS_EXPLORED

    #i am aware we havent covered dictionaries but i would assume we can still use them
    save_data = {
            "PLAYER_NAME": PLAYER_NAME,
            "PLAYER_HEALTH": PLAYER_HEALTH,
            "PLAYER_GOLD": PLAYER_GOLD,
            "PLAYER_INVENTORY": PLAYER_INVENTORY,

            "ROOMS_EXPLORED": ROOMS_EXPLORED,
            }

    with open("savestate.save", "wb") as file:
        pickle.dump(save_data, file)

    print("Game saved.\n")

def attempt_load_game():
    global PLAYER_NAME, PLAYER_HEALTH, PLAYER_GOLD, PLAYER_INVENTORY, ROOMS_EXPLORED

    try:
        with open("savestate.save", "rb") as file:
            save_data = pickle.load(file)

        PLAYER_NAME = save_data["PLAYER_NAME"]
        PLAYER_HEALTH = save_data["PLAYER_HEALTH"]
        PLAYER_GOLD = save_data["PLAYER_GOLD"]
        PLAYER_INVENTORY = save_data["PLAYER_INVENTORY"]
        ROOMS_EXPLORED = save_data["ROOMS_EXPLORED"]

        print("Game loaded successfully.\n")
        return True

    except FileNotFoundError:
        print("No saved file located.\n")
        return False

def collect_item(item_type):
    global PLAYER_INVENTORY

    PLAYER_INVENTORY.append(item_type)
    print(f"{item_type} was added to your inventory.\n")

def consume_item(item_type):
    global PLAYER_INVENTORY

    try:
        PLAYER_INVENTORY.remove(item_type)
    except ValueError:
        print("ERROR 1: Attempted to consume item not within player inventory.\n")
        return
    print(f"{item_type} was consumed.\n")

def next_room():
    global ROOMS_EXPLORED

    room_type = random.randint(1, 10)

    ROOMS_EXPLORED += 1

    #fight
    if room_type > 0 and room_type <= 4:
        run_combat()
    #treasure
    elif room_type <= 7:
        global PLAYER_GOLD
        gold_count = random.randint(10,30)
        PLAYER_GOLD += gold_count

        print("You discovered a treasure chest!\n" +
              f"You found {gold_count} gold!\n" +
              f"Total gold: {PLAYER_GOLD}\n"
              )
    #potion
    elif room_type <= 9:
        print("You found a Healing Potion!")
        collect_item("Healing Potion")
    #empty room
    elif room_type <= 10:
        print("You enter a dark, empty room.\n" +
              "There is nothing here.\n"
              )

def run_combat():
    print("FIGHT WOULD OCCUR HERE.\n")
    pass # TODO - run combat here

#the menu between encounters
def exploration_menu():
    global PLAYER_NAME, PLAYER_HEALTH, PLAYER_GOLD, PLAYER_INVENTORY, ROOMS_EXPLORED, ROOMS_TO_EXPLORE

    print("=== Exploration Phase ===\n" +
          f"Player: {PLAYER_NAME}\n" +
          f"Health: {PLAYER_HEALTH}\n" + 
          f"Gold: {PLAYER_GOLD}\n" + 
          f"Rooms Explored: {ROOMS_EXPLORED}/{ROOMS_TO_EXPLORE}\n\n" + 

          f"1. Explore Next Room\n" + 
          f"2. View Inventory\n" + 
          f"3. Use Healing Potion\n" + 
          f"4. Save Game\n" + 
          f"5. Quit Game\n"
          )

    command = get_action(5)

    #some empty space to make the output more readable for players
    print("\n\n\n")

    #next room
    if command == 1:
        next_room()
    #inventory
    elif command == 2:
        if len(PLAYER_INVENTORY) == 0:
            print("Inventory is empty.\n")
        else:
            print("Inventory Contents:")
            for i, item in enumerate(PLAYER_INVENTORY):
                print(f"{i+1}: {item}")
            print(f"Total items: {len(PLAYER_INVENTORY)}\n")
    #heal
    elif command == 3:
        if "Healing Potion" in PLAYER_INVENTORY:
            consume_item("Healing Potion")

            #find how many potions are left
            remaining_potions = 0
            for item in PLAYER_INVENTORY:
                if item == "Healing Potion":
                    remaining_potions += 1

            PLAYER_HEALTH += 25
            if PLAYER_HEALTH > 100:
                PLAYER_HEALTH = 100
            print("Consumed healing potion.\n"+
                  f"Health Restored: 25\n"+
                  f"Current Health: {PLAYER_HEALTH}\n"
                  f"Health Potions Remaining: {remaining_potions}\n"
                  )
        else:
            print("No healing potions availible.\n")
    #save
    elif command == 4:
        save_game()
    #quit
    elif command == 5:
        sys.exit()

def new_game():
    global ROOMS_EXPLORED, ROOMS_TO_EXPLORE

    initialize_info()
    print("")
    run_game()

def run_game():
    print("Welcome to the dungeon.\n" +
          "Complete 10 rooms to escape.\n"
          )

    while ROOMS_EXPLORED < ROOMS_TO_EXPLORE:
        exploration_menu() #this menu also opens up the combat menu so we just keep running this

def main():
    while True:
        print("=== Start Menu ===\n" +
              "1: New Game\n" +
              "2: Load Game\n" + 
              "3: Exit\n"
              )

        command = get_action(3)

        #new game
        if command == 1:
            new_game()
        #load game
        elif command == 2:
            load_successful = attempt_load_game()
            if load_successful:
                run_game()
        #quit
        elif command == 3:
            sys.exit()

if __name__ == "__main__":
    main()