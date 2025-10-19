print("Rock, Paper, Scissors!")
print("Type 'rock', 'paper', or 'scissors'. Type 'quit' to stop.")

while True:
    player = input("Your move: ").lower()
    if player == "quit":
        print("Thanks for playing!")
        break

    if player != "rock" and player != "paper" and player != "scissors":
        print("Invalid move! Try again.")
        continue

    computer = "rock" 

    print("Computer chose:", computer)

    if player == computer:
        print("It's a tie!")
    elif player == "paper":
        print("You win!")
    else:
        print("You lose!")