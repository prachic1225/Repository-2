import random

words = {
    "easy": ["cat", "dog", "sun"],
    "medium": ["python", "planet", "laptop"],
    "hard": ["programming", "artificial", "intelligence"]
}

score = 0

level = input("Choose level (easy/medium/hard): ").lower()
word = random.choice(words[level])
guessed = []

while True:
    display = "".join([c if c in guessed else "_" for c in word])
    print(display)

    if "_" not in display:
        score += 10
        print("🎉 Word guessed! Score:", score)
        break

    guess = input("Guess letter: ").lower()
    guessed.append(guess)
