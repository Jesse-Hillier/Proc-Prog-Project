import random
import sys
import pickle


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

    #next room
    if command == 1:
        ROOMS_EXPLORED += 1
    #inventory
    elif command == 2:
        if len(PLAYER_INVENTORY) == 0:
            print("Inventory is empty.\n")
        else:
            print("Inventory Contents:")
            for i, item in enumerate(PLAYER_INVENTORY):
                print(f"{i+1}: {item}")
            print("")
    #heal
    elif command == 3:
        pass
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