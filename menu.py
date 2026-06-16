import sys


def run_menu():

    # Print welcome to console
    print("Welcome to the number guessing game")

    # Get user input
    user_input = input("Would you like to play? (Y/N)").upper()
    if user_input == "Y":
        # Run the game
    else:
        print("Closing application...")
        sys.exit()


