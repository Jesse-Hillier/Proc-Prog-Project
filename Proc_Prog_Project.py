import random
import os
import pickle


player_name = "USERNAME"
player_health = 100
player_gold = 0
player_inventory = [] #holds strings

rooms_explored = 0
rooms_to_explore = 10 #how many rooms the player has to complete to finish the run


#when a new run is starting, we need to make sure all vars are reset
def initialize_info():
    player_name = input("Enter username:")
    player_health = 100
    player_gold = 0
    player_inventory = []

    rooms_explored = 0
    rooms_to_explore = 10

#the menu between encounters
def exploration_menu():
    print("=== Exploration Phase ===\n" +
          f"Player: {player_name}\n" +
          f"Health: {player_health}\n" + 
          f"Gold: {player_gold}\n" + 
          f"Rooms Explored: {rooms_explored}/{rooms_to_explore}\n\n" + 

          f"1. Explore Next Room\n" + 
          f"2. View Inventory\n" + 
          f"3. Use Healing Potion\n" + 
          f"4. Save Game\n" + 
          f"5. Quit Game\n"
          )

    command = -1
    while True:
        try:
            command = int(input("Enter action #:"))
            if command > 5 or command < 1:
                print("No action connected to this value.\n")
                continue
            break
        except ValueError:
            print("Please enter a valid integer.\n")
            continue

    # TODO - actually handle the commands here

def main():
    initialize_info()
    print("")
    while rooms_explored < rooms_to_explore:
        exploration_menu() #this menu also opens up the combat menu so we just keep running this

if __name__ == "__main__":
    main()