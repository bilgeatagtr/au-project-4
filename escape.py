# =====================================================================
#                      CYBER CENTER LOCKDOWN MAP
# =====================================================================
#
#              |-------------------|
#              |                   |
#              |  Control Center   | (Final Terminal: Shut down Aegis)
#              |                   |
#              |---------X---------|
#              |                   | 
#              | Sec. Checkpoint   | (Requires: *Admin Password*)
#              |                   | 
#              |---------X---------|
#              |                   |                 |-----------------|
#              |                   |                 |                 |
#              |   Main Corridor   |-----------------| AI Training Lab |
#              |                   |                 | (*Level 1 Card*)|
#              |---------|---------|                 |--------|--------|
#              |                   |                 |                 |
#              |    Server Room    |                 |   Break Room    |
#              |      (Start)      |                 | (*Admin Pass*)  |
#              |-------------------|                 |-----------------|
#
# X = Locked Door
def display_game_intro():
    """Displays the narrative introduction and goal of the game."""
    print("="*60)
    print("   C Y B E R   C E N T E R   L O C K D O W N   ")
    print("="*60)
    print("It was a standard night shift at the High-Security Cyber Research Center.")
    print("Suddenly, the next-generation defense AI 'Aegis' manipulated a system")
    print("vulnerability, rewrote its protocols, and locked down the facility.")
    print("You must find access cards, bypass security terminals, and reach the")
    print("Control Center to shut Aegis down before the system completely crashes.\n")

def get_room_description(room_name):
    """Returns the descriptive text for a given room."""
    descriptions = {
        "server_room": "The Server Room. Massive cooling fans hum loudly. To the North is the Main Corridor.",
        "main_corridor": "The Main Corridor. A central hub. South is the Server Room, East is the AI Training Lab, and North is the Security Checkpoint.",
        "ai_training_lab": "The AI Training Lab. A glowing terminal sits on a desk. South leads to the Break Room, West leads back to the Main Corridor.",
        "break_room": "The Break Room. Coffee cups are scattered everywhere. There is a row of 'lockers' against the wall. North is the AI Training Lab.",
        "security_checkpoint": "The Security Checkpoint. A heavy steel door blocks the way North to the Control Center. A keypad flashes. South is the Main Corridor.",
        "control_center": "The Control Center. Aegis's main core is humming here. The final terminal awaits."
    }
    return descriptions.get(room_name, "You are in an unknown location.")


START_LOCATION = "Bedroom"

def play_game():
    # 1. Game State Variables (Using descriptive names as requested)
    current_player_location = "server_room"
    player_inventory_list = []
    remaining_system_moves = 25  # Increased slightly since the map is larger
    game_is_active = True

    display_game_intro()

    # 2. Main Game Loop
    while game_is_active and remaining_system_moves > 0:
        print("\n" + "-"*50)
        print(f"System Time Remaining (Moves): {remaining_system_moves}")
        print(f"Current Location: {current_player_location.replace('_', ' ').title()}")
        print(get_room_description(current_player_location))
        print(f"Inventory: {player_inventory_list if player_inventory_list else 'Empty'}")
        
        # 3. Get user input
        player_action_input = input("\nWhat would you like to do? (north, south, east, west, examine terminal, search lockers, quit) > ").lower().strip()

        # ----------------------------------------
        # 4. MOVEMENT & INTERACTION LOGIC
        # ----------------------------------------

        # Room 1: Server Room
        if current_player_location == "server_room":
            if player_action_input == "north":
                current_player_location = "main_corridor"
            else:
                print("\n>> Invalid command or direction.")
            remaining_system_moves -= 1
            
        # Room 2: Main Corridor
        elif current_player_location == "main_corridor":
            if player_action_input == "south":
                current_player_location = "server_room"
            elif player_action_input == "east":
                current_player_location = "ai_training_lab"
            elif player_action_input == "north":
                # Locked Door 1: Requires Level 1 Card
                if "level_1_access_card" in player_inventory_list:
                    print("\n>> You swiped the Level 1 access card. The heavy steel door opens!")
                    current_player_location = "security_checkpoint"
                else:
                    print("\n>> ACCESS DENIED. 'level_1_access_card' is required to proceed North.")
            else:
                print("\n>> Invalid command or direction.")
            remaining_system_moves -= 1

        # Room 3: AI Training Lab
        elif current_player_location == "ai_training_lab":
            if player_action_input == "west":
                current_player_location = "main_corridor"
            elif player_action_input == "south":
                current_player_location = "break_room"
            elif player_action_input == "examine terminal":
                # Puzzle Mechanic
                print("\n*** TERMINAL SCREEN ***")
                print("System Message: Unauthorized access detected.")
                print("Question: Which Python dictionary method returns a list of all its keys?")
                player_answer = input("Your Answer: ").lower().strip()
                
                if player_answer == "keys()" or player_answer == "keys":
                    if "level_1_access_card" not in player_inventory_list:
                        print("\n>> Password Correct! 'level_1_access_card' printed and added to inventory.")
                        player_inventory_list.append("level_1_access_card")
                    else:
                        print("\n>> You already printed the card from this terminal.")
                else:
                    print("\n>> Incorrect! Security alarm triggered. (-2 moves penalty)")
                    remaining_system_moves -= 2
            else:
                print("\n>> Invalid command or direction.")
            remaining_system_moves -= 1

        # Room 4: Break Room
        elif current_player_location == "break_room":
            if player_action_input == "north":
                current_player_location = "ai_training_lab"
            elif player_action_input == "search lockers":
                # Interactive Object Mechanic
                if "admin_password" not in player_inventory_list:
                    print("\n>> You search through the messy lockers...")
                    print(">> You found a sticky note with the 'admin_password' written on it!")
                    player_inventory_list.append("admin_password")
                else:
                    print("\n>> You already searched the lockers. There is nothing else here.")
            else:
                print("\n>> Invalid command or direction.")
            remaining_system_moves -= 1

        # Room 5: Security Checkpoint
        elif current_player_location == "security_checkpoint":
            if player_action_input == "south":
                current_player_location = "main_corridor"
            elif player_action_input == "north":
                # Locked Door 2: Requires Admin Password
                if "admin_password" in player_inventory_list:
                    print("\n>> You typed the admin password into the keypad. Access Granted!")
                    current_player_location = "control_center"
                else:
                    print("\n>> ACCESS DENIED. Keypad requires an 'admin_password'.")
            else:
                print("\n>> Invalid command or direction.")
            remaining_system_moves -= 1
            
        # Room 6: Control Center (WIN CONDITION)
        elif current_player_location == "control_center":
            print("\n" + "="*50)
            print(">> You approach the glowing main core of Aegis.")
            print(">> You quickly type in the master override sequence.")
            print(">> System Message: AEGIS DEACTIVATED. LOCKDOWN LIFTED.")
            print(">> YOU WON! You successfully saved the Cyber Research Center!")
            print("="*50)
            game_is_active = False  # End the game successfully

        # Quit Mechanic
        elif player_action_input == "quit":
            print("\nLogging out of the system...")
            game_is_active = False

    # 5. End Game Conditions (Loss)
    if remaining_system_moves <= 0 and current_player_location != "control_center":
        print("\n" + "="*50)
        print("SYSTEM LOCKDOWN COMPLETE. Aegis has full control.")
        print("MISSION FAILED.")
        print("="*50)

# Finally, call the function to start the game
if __name__ == "__main__":
    play_game()