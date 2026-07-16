import random
choices = ['rock', 'paper', 'scissor']

while True:
    player = input("enter your choice (rock/paper/scissor): ").lower()
    if player not in choices:
        print("invalid choice, try again")
        continue

    computer = random.choice(choices)   
    print("computer:", computer)
    print("player:", player)

    if player == computer:
        print("it's a tie!")
    elif (player == 'rock' and computer == 'scissor') or \
         (player == 'paper' and computer == 'rock') or \
         (player == 'scissor' and computer == 'paper'):
        print("you won!")
    else:
        print("sorry, better luck next time!")

    again = input("do you wanna play again? (YES/NO): ").lower()
    if again != "yes":
        break

print("Bye")