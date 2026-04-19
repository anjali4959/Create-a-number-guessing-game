import random

# Generate a random number between 1 and 100
number = random.randint(1, 100)

attempts = 0

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > number:
        print("Too high! Try again.")
    elif guess < number:
        print("Too low! Try again.")
    else:
        print("Correct! You guessed the number.")
        print("Number of attempts:", attempts)
        break

  output 
Welcome to the Number Guessing Game!
Guess a number between 1 and 100

Enter your guess: 50
Too low! Try again.

Enter your guess: 75
Too high! Try again.

Enter your guess: 65
Too low! Try again.

Enter your guess: 70
Correct! You guessed the number.
Number of attempts: 4
