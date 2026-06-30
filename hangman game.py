import random

# ==========================================
#   HANGMAN GAME - Python Console Version
# ==========================================

#words ist
WORDS = ["python", "science", "keyboard", "monitor", "program"]

#hangman stages
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    ========="""
]

def display_word(secret_word, guessed_letters):
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def play_hangman(): #game function

    print("\n" + "="*40)
    print("     CODEALPHA HANGMAN GAME  ")
    print("="*40)

    #choice a random word
    secret_word = random.choice(WORDS)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print(f"\n Number OF Letters : {len(secret_word)}")
    print(f"YOU HAVE {max_wrong} CHANCES TO GUESS INCORRECTLY.\n")

    #GAMELOOP
    while wrong_guesses < max_wrong:

        # Show Hangman figure
        print(HANGMAN_STAGES[wrong_guesses])

        # show word
        current_display = display_word(secret_word, guessed_letters)
        print(f"\nWORD:  {current_display}")
        print(f"WRONG GUESSES: {wrong_guesses}/{max_wrong}")

        if guessed_letters:
            print(f"YOUR GUESSES : {', '.join(sorted(guessed_letters))}")

        #CHECK FOR A WIN
        if "_" not in current_display:
            print("\n" + "*"*20)
            print("  YOU WIN ")
            print(f" WORD : '{secret_word}'")
            print("*"*20)
            break

        # INPUT BY USER
        print("\n INPUT A LETTER ( NUMBERS & EMOJIS ARE NOT ALLLOWED: ", end="")
        guess = input().lower().strip()

        # Validation
        if len(guess) != 1:
            print("--PLEASE ENTER ONLY ONE LETTER--!")
            continue

        if not guess.isalpha():
            print("--ENTER A LETTER ONLY--!")
            continue

        if guess in guessed_letters:
            print(f"--'{guess}'YOU ALREADY GUESSED THAT LETTER!")
            continue

        #add letter to list
        guessed_letters.append(guess)

        # wrong or right
        if guess in secret_word:
            print(f"✅  CORRECT! '{guess}' THE LETTER IS IN THE WORD!")
        else:
            wrong_guesses += 1
            print(f"❌  WRONG GUESS ! '{guess}'TRY AGAIN...!")

    #LOST
    else:
        print(HANGMAN_STAGES[max_wrong])
        print("\n" + "^"*20)
        print(" YOU LOST! ")
        print("^"*20)

    #PLAY AGAIN
    print("\nPLAY AGAIN ? (yes/no): ", end="")
    again = input().lower().strip()
    if again in ["yes", "y", "yeah"]:
        play_hangman()
    else:
        print("\n GAME OVER ! \n")

# ==========================================
# Program start
# ==========================================
if __name__ == "__main__":
    play_hangman()

