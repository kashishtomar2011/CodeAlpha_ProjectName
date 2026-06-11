import random

def hangman():
    # predefined list of words
    words = ["python", "variable", "programming", "function", "algorithm", "developer"]

    while True:  # loop to restart game automatically
        word = random.choice(words).lower()   # ensure lowercase
        guessed_word = ["_"] * len(word)
        attempts = 6
        guess_letters = []

        print("\nWelcome to Hangman game!")
        print("You have 6 incorrect guesses allowed.")
        print("Word:", " ".join(guessed_word))
        print("This word is taken from programming words.")
        print(f"Hint: The word starts with '{word[0]}'.")

        while attempts > 0 and "_" in guessed_word:
            guess = input("Guess a letter: ").lower()

            # validate input
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single alphabet letter.")
                continue

            # check if already guessed
            if guess in guess_letters:
                print("You already guessed that letter.")
                continue

            guess_letters.append(guess)

            # check if guess is in word
            if guess in word:
                print(f"Good job! '{guess}' is in the word.")
                for i in range(len(word)):
                    if word[i] == guess:
                        guessed_word[i] = guess
            else:
                attempts -= 1
                print(f"Wrong guess! '{guess}' is not in the word. Attempts left: {attempts}")

            print("Word:", " ".join(guessed_word))

        # after loop ends, check win/lose
        if "_" not in guessed_word:
            print("🎉 Congratulations! You guessed the word:", word)
        else:
            print("❌ Game over! The word was:", word)

        # ask if player wants to continue
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing Hangman! Goodbye 👋")
            break

# Run the game
hangman()
