
import math

# Create an empty board
board = [" " for i in range(9)]

HUMAN = "X"
AI = "O"


# Display the board
def display_board():
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))
        if i < 6:
            print("---+---+---")
    print()


# Check winner
def check_winner():
    win_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in win_positions:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None


# Alpha-Beta Pruning
def alpha_beta(is_maximizing, alpha, beta):

    result = check_winner()

    # Terminal state utility
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if result == "Draw":
        return 0

    if is_maximizing:
        best = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = AI

                value = alpha_beta(False, alpha, beta)

                board[i] = " "

                best = max(best, value)
                alpha = max(alpha, best)

                if alpha >= beta:
                    break

        return best

    else:
        best = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = HUMAN

                value = alpha_beta(True, alpha, beta)

                board[i] = " "

                best = min(best, value)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best


# Find the best move for AI
def best_move():
    best_value = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = AI

            value = alpha_beta(False, -math.inf, math.inf)

            board[i] = " "

            if value > best_value:
                best_value = value
                move = i

    return move


# Main game
print("TIC TAC TOE")
print("You are X and AI is O")
print("Enter positions from 1 to 9")

display_board()

while True:

    # Human turn
    position = int(input("Enter your position (1-9): ")) - 1

    if position < 0 or position >= 9 or board[position] != " ":
        print("Invalid position! Try again.")
        continue

    board[position] = HUMAN
    display_board()

    result = check_winner()

    if result:
        break

    # AI turn
    print("AI is thinking...")

    move = best_move()
    board[move] = AI

    display_board()

    result = check_winner()

    if result:
        break


# Final result
if result == AI:
    print("AI Wins!")
elif result == HUMAN:
    print("You Win!")
else:
    print("Match Draw!")
