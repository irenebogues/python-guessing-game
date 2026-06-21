"""A number guessing game with selectable difficulty levels."""

import random


DIFFICULTIES = {
    "easy": {"maximum": 10, "guesses": 5},
    "medium": {"maximum": 50, "guesses": 7},
    "hard": {"maximum": 100, "guesses": 7},
}


def choose_difficulty():
    """Ask the player to choose a difficulty and return its settings."""
    print("\nChoose a difficulty:")
    print("1. Easy   (1-10, 5 guesses)")
    print("2. Medium (1-50, 7 guesses)")
    print("3. Hard   (1-100, 7 guesses)")

    shortcuts = {"1": "easy", "2": "medium", "3": "hard"}

    while True:
        choice = input("Enter 1, 2, 3, or a difficulty name: ").strip().lower()
        difficulty = shortcuts.get(choice, choice)

        if difficulty in DIFFICULTIES:
            return difficulty, DIFFICULTIES[difficulty]

        print("Please choose Easy, Medium, or Hard.")


def get_guess(maximum):
    """Return a valid whole-number guess inside the game's range."""
    while True:
        answer = input(f"Enter your guess (1-{maximum}): ").strip()

        try:
            guess = int(answer)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 1 <= guess <= maximum:
            return guess

        print(f"Your guess must be between 1 and {maximum}.")


def play_game():
    """Play one complete round of the guessing game."""
    print("Number Guessing Game")
    difficulty, settings = choose_difficulty()

    maximum = settings["maximum"]
    guesses_left = settings["guesses"]
    secret_number = random.randint(1, maximum)

    print(f"\n{difficulty.title()} mode selected.")
    print(f"I am thinking of a number from 1 to {maximum}.")

    while guesses_left > 0:
        print(f"\nGuesses left: {guesses_left}")
        guess = get_guess(maximum)

        if guess == secret_number:
            guesses_used = settings["guesses"] - guesses_left + 1
            print(f"You got it in {guesses_used} guess{'es' if guesses_used != 1 else ''}!")
            break

        if guess < secret_number:
            print("Too low.")
        else:
            print("Too high.")

        guesses_left -= 1
    else:
        print("\nYou ran out of guesses.")
        print(f"The number was: {secret_number}")

    print("Game over.")


if __name__ == "__main__":
    play_game()
