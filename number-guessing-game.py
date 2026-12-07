import random


def main():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("Number Guessing Game!")
    print("Picked a number between 1 and 100. Try to guess it.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Correct! The secret number was {secret_number}.")
            print(f"You guessed it in {attempts} attempts.")
            break


if __name__ == "__main__":
    main()
