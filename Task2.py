import random

def guessing_game():
    
    secret_number = random.randint(1, 100)
    attempts = 0
    guess = None

    print(" Welcome to the Number Guessing Game! ")
    print("I have selected a secret number between 1 and 100.")
    print("Can you guess what it is?")

    
    while guess != secret_number:
        
        try:
            guess_str = input("\nEnter your guess: ")
            guess = int(guess_str)
        except ValueError:
            print("Invalid input! Please enter a whole number.")
            
            continue

        
        attempts += 1

        
        if guess < secret_number:
            print("Too low! Try guessing a higher number. 🤔")
        elif guess > secret_number:
            print("Too high! Try guessing a lower number. 🧐")
        else:
            
            print(f"\n Congratulations! You guessed it right! The secret number was {secret_number}.")
            
            print(f"It took you {attempts} attempts to find the number. Well done! ")


if __name__ == "__main__":
    guessing_game()