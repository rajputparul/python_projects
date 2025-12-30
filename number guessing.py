# import random  
# secret_number = random.randint(1, 100)

# attempts = 0 

# print("Welcome to Number Guessing Game!")
# print("Main 1 se 100 ke beech ek number soch chuka hoon")

# while True:
#     guess = int(input("Apna guess enter karo: "))
#     attempts += 1

#     if guess > secret_number:
#         print("Too High! Thoda chhota number try karo.")
#     elif guess < secret_number:
#         print("Too Low! Thoda bada number try karo.")
#     else:
#         print(f"Congratulations! Tumne {attempts} attempts me sahi guess kar liya.")
#         break








import random

def choose_level():
    print("\n Choose Level:")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    level = input("Enter level (1/2/3): ")

    if level == "1":
        return 10, 5
    elif level == "2":
        return 50, 7
    elif level == "3":
        return 100, 10
    else:
        print("Invalid choice. Default Easy selected.")
        return 10, 5


def play_game():
    max_number, max_attempts = choose_level()
    secret_number = random.randint(1, max_number)

    attempts = 0
    score = 0

    print(f"\n I have chosen a number between 1 and {max_number}")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess > secret_number:
                print("Too High!")
            elif guess < secret_number:
                print("Too Low!")
            else:
                score = (max_attempts - attempts + 1) * 10
                print(f"\nYou Win!")
                print(f"Attempts Used: {attempts}")
                print(f"Score: {score}")
                return

        except ValueError:
            print("Please enter a valid number.")

    print("\nGame Over!")
    print(f"The correct number was: {secret_number}")

while True:
    print("\nWelcome to")
    print("NUMBER GUESSING GAME")
    print("Guess the correct number!")


    play_game()

    again = input("\n Do you want to play again? (y/n): ").lower()
    if again != "y":
        print("\n Thanks for playing! See you soon.")
        break
