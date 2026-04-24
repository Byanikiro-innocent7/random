import random

number = random.randint(1, 100)
attempts = 0
max_attempts = 7

print("Guess a number between 1 and 100")

while attempts < max_attempts:
    guess = input("Enter your guess: ")

    # check range
    if not guess.isdigit():
        print("Invalid input. Enter a number.")
        continue

    guess = int(guess)

    # check range
    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100.")
        continue

    attempts += 1

    if guess < number:
        print("Too low")
    elif guess > number :
        print("Too high")
    else:
        print(f"Correct! you got it in {attempts} attempts.")
        break
else:
    print(f"Game over! The number was {number}")