import random
import string

print("PASSWORD GENERATOR")

while True:
    try:
        length = int(input("\nEnter password length: "))

        if length < 4:
            print("Password length should be at least 4")
            continue

        characters = (
            string.ascii_letters +   
            string.digits +          
            string.punctuation       
        )

        password = ""
        for i in range(length):
            password += random.choice(characters)

        print("Generated Password:", password)

    except ValueError:
        print("Please enter a valid number")
        continue

    choice = input("\nGenerate again? (y/n): ").lower()
    if choice != "y":
        print("Bye! Stay safe.")
        break
