import random
from pstats import count_calls

# Global Vars
random_num_range = 50
num_guesses = 5

def run_game_menu():
    print("----------------------------------")
    print("Welcome to the Random Number Guessing Game")

def game_instructions():
    print (f"Guess a number between 1 and {random_num_range}. I will tell you if")
    print (f"you guessed too low or too high. You have {num_guesses} total guesses")
    print("----------------------------------")

def run_game():
    play_game = True
    run_game_menu()
    while (play_game):
        in_current_game = True
        won_game = False
        count_guesses = 0
        random_num = random.randint(1, random_num_range)

        game_instructions()

        while (in_current_game and count_guesses < num_guesses):
            user_guess = int(input("Guess a number: "))

            if user_guess == random_num:
                print("You guessed the correct number! You win!")
                in_current_game = False
                won_game = True
            elif user_guess > random_num:
                print("You guessed too high!")
                count_guesses += 1
            else:
                print("You guessed too low!")
                count_guesses += 1

        if not won_game:
            print(f"You ran out of attempts! The number was {random_num}")

        play_again = input("Would you like to play again? (Y/N)").upper()

        if play_again == "N":
            play_game = False