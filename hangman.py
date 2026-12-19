import random

HANGMAN_STAGES = [
    """
       +---+

       |   |
           |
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
           |
    =========
    """,
    """
       +---+

       |   |
       O   |

       |   |
           |
           |
    =========
    """,
    """
       +---+

       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+

       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+

       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+

       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

def play_round():
    # Strictly uses 5 predefined words with helpful hints
    word_bank = {
        "python": "A popular high-level programming language named after a comedy group.",
        "github": "A cloud platform used for version control and hosting code.",
        "script": "A file containing a sequence of commands executed by an interpreter.",
        "syntax": "The set of rules that defines the structure of a programming language.",
        "module": "A Python file containing reusable functions and variables."
    }

    secret_word = random.choice(list(word_bank.keys()))
    hint = word_bank[secret_word]
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6
    hint_used = False

    while incorrect_guesses < max_attempts:
        print(HANGMAN_STAGES[incorrect_guesses])
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        
        print(f"Word      : {' '.join(display_word)}")
        print(f"Guessed   : {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Attempts  : {max_attempts - incorrect_guesses} remaining")
        if not hint_used:
            print("Tip       : Type '?' for a word hint (costs 1 attempt)")

        # Check win condition
        if "_" not in display_word:
            print(f"\n🎉 VICTORY! You guessed '{secret_word.upper()}' with {max_attempts - incorrect_guesses} attempts left!")
            return True

        guess = input("\nEnter a letter (or '?'): ").lower().strip()

        # Hint mechanic
        if guess == "?":
            if hint_used:
                print("⚠️ You already used your hint!")
            elif incorrect_guesses >= max_attempts - 1:
                print("⚠️ Not enough attempts left to trade for a hint!")
            else:
                hint_used = True
                incorrect_guesses += 1
                print(f"💡 HINT: {hint}")
            continue

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Invalid input. Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a new letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"✅ Nice! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"❌ Missed! '{guess}' is not in the word.")

    print(HANGMAN_STAGES[max_attempts])
    print(f"💀 GAME OVER! The correct word was '{secret_word.upper()}'.")
    return False

def main():
    wins = 0
    losses = 0

    print("=" * 50)
    print("🎮 HANGMAN: DEVELOPER EDITION 🎮")
    print("=" * 50)

    while True:
        won = play_round()
        if won:
            wins += 1
        else:
            losses += 1

        print("\n" + "-" * 30)
        print(f"🏆 SCOREBOARD | Wins: {wins} | Losses: {losses}")
        print("-" * 30)

        again = input("Play another round? (y/n): ").lower().strip()
        if again != 'y':
            print("\nThanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    main()

