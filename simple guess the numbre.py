

import random

def play():
    number = random.randint(1, 100)
    print("I'm thinking of a number between 1 and 100 ")
    attempts = 0 
    
    while True:
        guess = input("Enter your guess (or 'i' to quit): ")
        if guess.lower() == "i":
            print("Goodbye")
            break 
        if not guess.isdigit():
            print("Please enter a valid integer.")
            continue
        
        guess = int(guess)
        attempts += 1 
        
        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print(f"Correct! The number was {number}. You guessed it in {attempts} attempts.")
            break

if __name__ == "__main__":
    play()
