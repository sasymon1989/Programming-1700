#Sonja Walsh
#W0157126

#Tech Check 4

import random

def print_intro():
    print("Welcome to my Rock Paper Scissors game!" 
        "\n" "Choose rock, paper or scissors." "\n")

def computer():
    computer_choice = random.choice(["rock", "paper", "scissors"])
    return computer_choice

def main():
    print_intro()

    weapon = input("Enter your choice: ").lower().strip()


    if weapon not in ["rock", "paper", "scissors"]:
        print("Invalid input. Please run the program again.")
        return

    computer_choice = computer()

    print("\n" "A mighty duel! Here are the results:")
    print(f"The player chose {weapon}.")
    print(f"The computer chose {computer_choice}.")
    print(battle_outcome(weapon, computer_choice))


def battle_outcome(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It was a tie!"

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")):
        return "You won!"

    else:
        return "You lose!"


main()
