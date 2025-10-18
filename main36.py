import random

def get_hint(secret_number, guess, hint_level):
    if hint_level == 1:
        if guess < secret_number:
            return "Try a higher number."
        else:
            return "Try a lower number."
    elif hint_level == 2:
        if secret_number % 2 == 0:
            return "Hint: The secret number is even."
        else:
            return "Hint: The secret number is odd."
    elif hint_level == 3:
        if secret_number % 3 == 0:
            return "Hint: The secret number is divisible by 3."
        else:
            return "Hint: The secret number is not divisible by 3."
    elif hint_level == 4:
        return f"Hint: The secret number is between {max(1, secret_number-5)} and {min(100, secret_number+5)}."
    else:
        return "No more hints available!"

def guess_the_number():
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("Welcome to 'Guess the Number'!")
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.\n")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            if guess < 1 or guess > 100:
                print("Please guess a number within the range 1 to 100.")
                continue
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            break
        else:
            print("Wrong guess.")
            hint = get_hint(secret_number, guess, attempts)
            print(hint)
            print(f"Attempts left: {max_attempts - attempts}\n")
    else:
        print(f"Game Over! The number I was thinking of was {secret_number}.")

if __name__ == "__main__":
    guess_the_number()