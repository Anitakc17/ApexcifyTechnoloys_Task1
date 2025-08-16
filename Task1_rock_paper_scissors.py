import random

options = ['rock', 'paper', 'scissors']
wins = {'rock': 'scissors', 'paper': 'rock', 'scissors': 'paper'}

def get_user_choice():
    while True:
        choice = input("Choose rock, paper or scissors (or 'quit' to exit): ").strip().lower()
        if choice in options:
            return choice
        if choice in ('quit', 'q', 'exit'):
            return None
        print("Invalid choice. Try again.")

def get_computer_choice_random():
    return random.choice(options)

def determine_winner(user, comp):
    if user == comp:
        return 'tie'
    if wins[user] == comp:
        return 'user'
    return 'computer'

def play_game():
    user_score = comp_score = 0
    rounds = 0
    while True:
        user_choice = get_user_choice()
        if user_choice is None:
            break
        comp_choice = get_computer_choice_random()
        result = determine_winner(user_choice, comp_choice)
        rounds += 1
        if result == 'user':
            user_score += 1
            print(f"You chose {user_choice}, computer chose {comp_choice}. You win this round!")
        elif result == 'computer':
            comp_score += 1
            print(f"You chose {user_choice}, computer chose {comp_choice}. Computer wins this round.")
        else:
            print(f"Both chose {user_choice}. It's a tie.")
        print(f"Score -> You: {user_score}  Computer: {comp_score}\n")

    print(f"Game over. Final score after {rounds} rounds -> You: {user_score}  Computer: {comp_score}")

if __name__ == '__main__':
    play_game()
