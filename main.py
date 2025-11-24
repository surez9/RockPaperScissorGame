import random

options = ['rock', 'paper', 'scissors']

win_conditions = {
    "rock":"scissors",
    "paper":"rock",
    "scissors":"paper",
}

def play_game():
    while True:
        user = input("Enter your choice (rock, paper, or scissors) or 'q' to quit: ").lower()

        if user == 'q':
            print('Thanks for playing!')
            break

        if user not in options:
            print('Please choose from rock, paper, or scissors')
            continue

        computer_choice = random.choice(options)

        print("Computer chose: " + computer_choice)
        print("You chose: " + user)

        if computer_choice == user:
            print('It\'s a tie!')
        elif computer_choice == win_conditions[user]:
            print('You win!')
        else:
            print('Computer wins!')

if  __name__ == '__main__':
    play_game()