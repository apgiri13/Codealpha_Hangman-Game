
import random
words = ["python", "programming", "hang", "vapour", "cold"]
word = random.choice(words)

guessed_word = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("Welcome to Hangman!")
print("Guess the word: ", " ".join(guessed_word))

while attempts > 0 and "_" in guessed_word:
    guess = input("Enter a letter: ").lower()
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    else:
        guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

    print("Current word:", " ".join(guessed_word))
if "_" not in guessed_word:
    print(" Congratulations! You guessed the word:", word)
else:
    print(" Game over! The word was:", word)

       

