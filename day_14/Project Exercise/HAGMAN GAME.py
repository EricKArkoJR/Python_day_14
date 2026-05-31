import random

# ---------- HANGMAN GAME ----------
def hangman():
    words = ["python", "ghana", "biology", "computer", "science"]
    word = random.choice(words)

    guessed = []
    tries = 6

    print("\n HANGMAN GAME STARTED!")

    while tries > 0:
        display = " ".join([letter if letter in guessed else "_" for letter in word])
        print("\nWord:", display)

        guess = input("Guess a letter: ").lower()

        if guess in guessed:
            print("Already guessed!")
            continue

        guessed.append(guess)

        if guess not in word:
            tries -= 1
            print("Wrong! Tries left:", tries)
        else:
            print("Correct!")

        if all(letter in guessed for letter in word):
            print(" You won! Word was:", word)
            return 1  # score

    print(" You lost! Word was:", word)
    return 0


# ---------- WORD GUESS GAME ----------
def word_guess():
    words = ["apple", "table", "water", "school", "phone"]
    word = random.choice(words)

    print("\n WORD GUESS GAME STARTED!")

    guess = input("Guess the whole word: ").lower()

    if guess == word:
        print(" Correct!")
        return 1
    else:
        print(" Wrong! The word was:", word)
        return 0


# ---------- MAIN MENU ----------
def main():
    score = 0

    while True:
        print("\n===== WORD GAME SYSTEM =====")
        print("1. Play Hangman")
        print("2. Play Word Guess")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            score += hangman()

        elif choice == "2":
            score += word_guess()

        elif choice == "3":
            print("\n Final Score:", score)
            print("Thanks for playing!")
            break

        else:
            print("Invalid choice!")


main()