
import random

print("==============================")
print("       WELCOME TO HANGMAN")
print("==============================")

print("Let's play the word guessing game!")
print("You have 6 chances to guess the word.")
print("Good Luck!")

words = ["apple", "mango", "python", "school", "banana"]

word = random.choice(words)
guessed_letters = []
chances = 6

hangman_stages = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

while chances > 0:
    print(hangman_stages[6 - chances])    
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Chances left:", chances)
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
    elif guess in word:
        guessed_letters.append(guess)
        print("Correct guess!")
    else:
        guessed_letters.append(guess)
        chances -= 1
        print("Wrong guess!")

    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        break

if chances == 0:
    print("Game over! The word was:", word)
    