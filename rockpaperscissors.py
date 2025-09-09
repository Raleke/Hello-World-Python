import random

options = ("rock", "paper", "scissor")
is_running = True

while is_running:

    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter your choice (rock, paper,scissor): ")

    print(f"player:{player}")
    print(f"computer:{computer}")

    if player == computer:
        print("It's a tie!")
    elif player == "rock" and computer == "scissor":
        print("You win!")
    elif player == "paper" and computer == "rock":
        print("You win!")
    elif player == "scissor" and computer == "paper":
        print("You win!")
    else:
        print("You lose!")

    if not input("Do you want to play again? (y/n): ").lower()== "y":
        is_running = False

print("Thank you for playing!")