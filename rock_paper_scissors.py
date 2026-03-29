import random

def play_game():
    options = ["rock", "paper", "scissors"]

    user_input = input("Enter rock, paper, or scissors: ").lower()

    if user_input not in options:
        print("Error: Invalid choice. Please enter 'rock', 'paper', or 'scissors'.")
        return

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    if user_input == computer_choice:
        print("It's a tie!")
    elif (user_input == "rock" and computer_choice == "scissors") or \
         (user_input == "paper" and computer_choice == "rock") or \
         (user_input == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("You lose!")

play_game()
