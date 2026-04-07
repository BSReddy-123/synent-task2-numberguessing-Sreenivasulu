import random

# Generate random number
number = random.randint(1, 100)
print("The Selected Number:",number)
attempts = 0

print("Guess the number between 1 and 100")

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number:
            print("Too low")
        elif guess > number:
            print("Too high")
        else:
            print("Correct! You guessed the number in", attempts, "attempts")
            break

    except ValueError:
        print("Please enter a valid number")
