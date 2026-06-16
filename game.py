
# Global Vars
random_num_range = 50
num_guesses = 5

def run_game_menu():
    print("----------------------------------")
    print("Welcome to the Random Number Guessing Game")

def game_instructions():
    print (f"Guess a number between 1 and {random_num_range}. I will tell you if")
    print ("you guessed too low or too high. You have {num_guesses} total guesses")

def run_game():
    run_game_menu()
