
import random

print("=" * 40)
print("       ROCK PAPER SCISSORS GAME")
print("=" * 40)

choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0

while True:

    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "4":
        print("\nThanks for playing!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice! Try again.")
        continue

    player = choices[int(choice) - 1]
    computer = random.choice(choices)

    print("\nYou chose:", player)
    print("Computer chose:", computer)

    if player == computer:
        print("Result: It's a Draw!")

    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        print("Result: You Win!")
        player_score += 1

    else:
        print("Result: Computer Wins!")
        computer_score += 1

    print("\n----- SCOREBOARD -----")
    print("Your Score:", player_score)
    print("Computer Score:", computer_score)

print("\n===== FINAL SCORE =====")
print("Your Score:", player_score)
print("Computer Score:", computer_score)
print("=======================")
