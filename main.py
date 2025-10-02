import random
choise=["rock","paper","scissor"]
#game loop
while True:
    computer = random.choice(choise)
    player=None

    while player not in choise:
        player = input("rock, paper, or scissor: ").lower()

        if player == computer :
            print("computer:", computer)
            print("player:", player)
            print("tie")
        elif player == "rock" and computer == "scissor":
            print("computer:", computer)
            print("player:", player)
            print("you win")
        elif player == "rock" and computer == "paper":
            print("computer:", computer)
            print("player:", player)
            print("you lose")
        elif player == "paper" and computer == "scissor":
            print("computer:", computer)
            print("player:", player)
            print("you lose")
        elif player == "paper" and computer == "rock":
            print("computer:", computer)
            print("player:", player)
            print("you win")
        elif player == "scissor" and computer == "paper":
            print("computer:", computer)
            print("player:", player)
            print("you win")
        elif player == "scissor" and computer == "rock":
            print("computer:", computer)
            print("player:", player)
            print("you lose")
        again = input("Do you want to play again? (yes/no): ").lower()
        if again != "yes":
            print("Thank you for playing!")
            break

