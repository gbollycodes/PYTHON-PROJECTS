import random

choices = ["rock", "paper", "scissors"]
scores = {"player": 0, "computer": 0, "ties": 0}

print("Welcome to Rock, Paper, Scissors!")
print("Type 'rock', 'paper', 'scissors', or 'quit' to stop.")

while True:
    player_choice = input("Your move: ").strip().lower()

    if player_choice == "quit":
        print("Final score:")
        print(f"Player: {scores['player']}")
        print(f"Computer: {scores['computer']}")
        print(f"Ties: {scores['ties']}")
        break

    if player_choice not in choices:
        print("Please choose rock, paper, scissors, or quit.")
        continue

    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    if player_choice == computer_choice:
        print("It's a tie!")
        scores["ties"] += 1
    elif (
        (player_choice == "rock" and computer_choice == "scissors")
        or (player_choice == "paper" and computer_choice == "rock")
        or (player_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win this round!")
        scores["player"] += 1
    else:
        print("Computer wins this round!")
        scores["computer"] += 1

    print(f"Current score -> Player: {scores['player']}, Computer: {scores['computer']}, Ties: {scores['ties']}")
