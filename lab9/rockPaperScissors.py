# Karlee Wasson   11-19-25
# Lab 9 
# Rock paper scissors in python


import random

VALID_MOVES = ("Rock", "Paper", "Scissors")


def generateComputerMove():

    return random.choice(VALID_MOVES)

def _normalize_move(move):
    # - strips whitespace
    # - capitalizes to match VALID_MOVES
    return move.strip().capitalize()

def determineWinner(move1, move2):
    m1 = _normalize_move(move1)
    m2 = _normalize_move(move2)

    if m1 == m2:
        return "Draw"
    if (m1 == "Rock" and m2 == "Scissors") or (m2 == "Rock" and m1 == "Scissors"):
        return "Rock"
    if (m1 == "Paper" and m2 == "Rock") or (m2 == "Paper" and m1 == "Rock"):
        return "Paper"
    if (m1 == "Scissors" and m2 == "Paper") or (m2 == "Scissors" and m1 == "Paper"):
        return "Scissors"

    raise ValueError(f"Invalid moves: {move1!r}, {move2!r}")

def playRound(humanMove):
    human = _normalize_move(humanMove)
    if human not in VALID_MOVES:
        raise ValueError(f"Invalid human move: {humanMove!r}")

    computer = generateComputerMove()
    winner_move = determineWinner(human, computer)

    if winner_move == "Draw":
        result = "Draw!"
    elif winner_move == human:
        result = "Human Wins!"
    else:
        result = "Computer Wins!"


    print(f"You chose: {human}")
    print(f"Computer chose: {computer}")
    print(result)
    print("-" * 30)

    return result

def _get_odd_number_of_rounds():
    while True:
        user_input = input("How many rounds would you like to play (must be an odd number)? ")
        try:
            rounds = int(user_input)
            if rounds <= 0:
                print("Please enter a positive integer.")
            elif rounds % 2 == 0:
                print("Please enter an ODD number so there is a clear winner.")
            else:
                return rounds
        except ValueError:
            print("Please enter a valid integer.")

def _get_human_move():
    while True:
        move = input("Enter your move (Rock, Paper, or Scissors): ")
        normalized = _normalize_move(move)
        if normalized in VALID_MOVES:
            return normalized
        else:
            print("Invalid move. Please type Rock, Paper, or Scissors.")

def main():
    print("=== Rock Paper Scissors ===")
    print("You will play against the computer.")
    print("First to win more than half of the rounds wins the match!")
    print()

    total_rounds = _get_odd_number_of_rounds()
    rounds_needed_to_win = (total_rounds // 2) + 1

    human_wins = 0
    computer_wins = 0
    round_number = 1

    while human_wins < rounds_needed_to_win and computer_wins < rounds_needed_to_win:
        print(f"--- Round {round_number} ---")
        human_move = _get_human_move()
        result = playRound(human_move)

        if result == "Human Wins!":
            human_wins += 1
        elif result == "Computer Wins!":
            computer_wins += 1

        print(f"Score: Human {human_wins} - Computer {computer_wins}")
        print()

        round_number += 1

    if human_wins > computer_wins:
        print(">>> You won the match!")
    else:
        print(">>> The computer won the match. Better luck next time!")

    print("Thanks for playing Rock Paper Scissors!")

if __name__ == "__main__":
    main()