import random

# List of predefined words
words = ["python", "apple", "chair", "house", "plant"]

# Choose a random word
word = random.choice(words)
guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")

while incorrect_guesses < max_guesses:
    # Display the word with guessed letters
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print(f"Incorrect guesses left: {max_guesses - incorrect_guesses}")

    # Check if the word is fully guessed
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word!")
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❗ Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess not in word:
        incorrect_guesses += 1
        print("❌ Wrong guess!")

# Game over condition
if incorrect_guesses == max_guesses:
    print("\n💀 Game Over!")
    print("The word was:", word)
