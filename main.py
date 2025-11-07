import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

def Difficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if level == 'easy':
        return 10
    else:
        return 5

def select_number():
    return random.randint(1, 100)

def playgame():
    number_to_guess = select_number()
    attempts = Difficulty()
    temp = attempts + 1
    print(f"You have {attempts} attempts to guess the number.")

    while attempts > 0:
        guess = int(input("Enter your guess: "))
        if guess > number_to_guess:
            print(f"Incorrect! The number is less than {guess}")
            attempts -= 1
        if guess < number_to_guess:
            print(f"Incorrect! The number is greater than {guess}")
            attempts -= 1
        if guess == number_to_guess:
            temp -= attempts
            print(f"Congratulations! You guessed the correct number in {temp} attempts")
            attempts == 0
            break
        
playgame()
