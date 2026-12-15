
SECRET = 37
MAX_ATTEMPTS = 7

attempts = 0

print("Guess the secret number between 1 and 100.")

while attempts < MAX_ATTEMPTS:

    guess = input(f"Attempt {attempts + 1}/{MAX_ATTEMPTS} - your guess: ")

    try:
        guess = int(guess)
    except ValueError:
        print("Please enter a whole number (this does not use an attempt).")
        continue

    attempts += 1

    if guess < SECRET:
        print("Too low!")

    elif guess > SECRET:
        print("Too high!")

    else:
        print(f"Correct! You got it in {attempts} attempts.")
        break

else:
    print(f"Out of attempts! The number was {SECRET}.")
