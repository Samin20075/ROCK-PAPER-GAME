import random 

def get_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "It's a tie!"

    beats = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if beats[player_choice] == computer_choice:
        return "You win!"
    else:
        return "Computer wins!"

player_choice = input("Enter your choice (rock, paper, scissors): ").lower()
if player_choice not in ["rock", "paper", "scissors"]:
    print("Invalid choice. Please choose rock, paper, or scissors.")
else:
    computer_choice = random.choice(["rock", "paper", "scissors"])
    print(f"Computer chose: {computer_choice}")
    result = get_winner(player_choice, computer_choice)
    print(result)