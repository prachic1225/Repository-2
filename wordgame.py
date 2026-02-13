import random

def word_game():
    words = ["python", "computer", "science", "programming", "keyboard"]
    word = random.choice(words)
    guessed_letters = []
    attempts = 26

    print("🎮 Welcome to the Word Guessing Game!")
    print("You have", attempts, "attempts.")
    print("_ " * len(word))

    while attempts > 0:
        guess = input("\nGuess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("❌ Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Good guess!")
        else:
            attempts -= 1
            print("❌ Wrong guess! Attempts left:", attempts)

        # Display current word state
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print(display_word)

        # Check if word is fully guessed
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", word)
            break

    else:
        print("\n💀 Game Over! The word was:", word)


# Run the game
word_game()
