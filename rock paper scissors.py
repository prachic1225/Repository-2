import random

def play_game():
    """
    Runs a single round of the Rock Paper Scissors game.
    """
    options = ["rock", "paper", "scissors"]
    user_choice = input("Enter a choice (rock, paper, scissors): ").lower()
    computer_choice = random.choice(options)

    print(f"\nYou chose {user_choice}, computer chose {computer_choice}.")

    if user_choice == computer_choice:
        print(f"Both players selected {user_choice}. It's a tie!")
    elif user_choice == "rock":
        if computer_choice == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif user_choice == "paper":
        if computer_choice == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif user_choice == "scissors":
        if computer_choice == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")
    else:
        # Handles invalid user input
        print("That's not a valid play. Check your spelling!")

# To run the game once:
play_game()
