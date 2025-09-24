
import string
import random

def generate_password(length):
    # All possible characters: letters (upper+lower), digits, punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly pick 'length' characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password 
    
def main(): 
    print("=== Password Generator ===")
    try:
        length = int(input("Enter password length: "))
        if length <= 0:
            print("Password length must be greater than 0.")
            return 
        password = generate_password(length)
        print(f"Your generated password: {password}")
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()