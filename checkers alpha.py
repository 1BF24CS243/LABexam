ROWS = 6
COLS = 7

def check_winner(board, player):
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] != player:
                continue

            if c <= 3 and all(board[r][c+i] == player for i in range(4)):
                return True

            if r <= 2 and all(board[r+i][c] == player for i in range(4)):
                return True

            if r <= 2 and c <= 3 and all(board[r+i][c+i] == player for i in range(4)):
                return True

            if r <= 2 and c >= 3 and all(board[r+i][c-i] == player for i in range(4)):
                return True

    return False


def minimax(board, depth, alpha, beta, maximizing):
    if check_winner(board, "R"):
        return 1
    if check_winner(board, "Y"):
        return -1
    if depth == 0 or all(board[0][c] != " " for c in range(COLS)):
        return 0

    if maximizing:
        best = -float('inf')

        for c in range(COLS):
            for r in range(ROWS-1, -1, -1):
                if board[r][c] == " ":
                    board[r][c] = "R"
                    score = minimax(board, depth-1, alpha, beta, False)
                    board[r][c] = " "

                    best = max(best, score)
                    alpha = max(alpha, best)

                    if beta <= alpha:
                        break
                    break

        return best

    else:
        best = float('inf')

        for c in range(COLS):
            for r in range(ROWS-1, -1, -1):
                if board[r][c] == " ":
                    board[r][c] = "Y"
                    score = minimax(board, depth-1, alpha, beta, True)
                    board[r][c] = " "

                    best = min(best, score)
                    beta = min(beta, best)

                    if beta <= alpha:
                        break
                    break

        return best


board = [[" " for _ in range(COLS)] for _ in range(ROWS)]

while True:
    for row in board:
        print(row)

    col = int(input("Enter column for Red (0-6): "))

    if col < 0 or col >= COLS or board[0][col] != " ":
        print("Invalid move")
        continue

    for r in range(ROWS-1, -1, -1):
        if board[r][col] == " ":
            board[r][col] = "R"
            break

    if check_winner(board, "R"):
        print("Red wins!")
        break

    if all(board[0][c] != " " for c in range(COLS)):
        print("Draw!")
        break

    best_score = float('inf')
    best_col = -1

    for c in range(COLS):
        if board[0][c] == " ":
            for r in range(ROWS-1, -1, -1):
                if board[r][c] == " ":
                    board[r][c] = "Y"
                    score = minimax(board, 3, -float('inf'),
                                    float('inf'), True)
                    board[r][c] = " "

                    if score < best_score:
                        best_score = score
                        best_col = c
                    break

    if best_col == -1:
        print("Draw!")
        break

    for r in range(ROWS-1, -1, -1):
        if board[r][best_col] == " ":
            board[r][best_col] = "Y"
            break

    if check_winner(board, "Y"):
        print("Yellow wins!")
        break