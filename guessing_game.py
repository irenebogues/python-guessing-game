import random


secret_number = random.randint(1, 10)
guesses_left = 5

print("Number Guessing Game")
print("I am thinking of a number from 1 to 10.")

while guesses_left > 0:
    print()
    print("Guesses left:", guesses_left)

    guess = input("Enter your guess: ")
    guess = int(guess)

    if guess == secret_number:
        print("You got it!")
        break
    elif guess < secret_number:
        print("Too low.")
    else:
        print("Too high.")

    guesses_left = guesses_left - 1

if guesses_left == 0:
    print()
    print("You ran out of guesses.")
    print("The number was:", secret_number)

print("Game over.")
