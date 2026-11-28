# 1. Winning lines for Tic-Tac-Toe
wins = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)]


def winner(board):
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None


# 2. Search the tree, pruning when alpha reaches beta
def alpha_beta(board, turn, alpha, beta):
    result = winner(board)
    if result == "O":
        return 1
    if result == "X":
        return -1
    if " " not in board:
        return 0

    best = -2 if turn == "O" else 2
    next_turn = "X" if turn == "O" else "O"
    for i in range(9):
        if board[i] != " ":
            continue

        board[i] = turn
        value = alpha_beta(board, next_turn, alpha, beta)
        board[i] = " "

        if turn == "O":
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)

        if alpha >= beta:
            break

    return best


# 3. Compare the legal moves for O
def move_scores(board):
    scores = {}
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            scores[i] = alpha_beta(board, "X", -2, 2)
            board[i] = " "
    return scores


if __name__ == "__main__":
    board = ["X", " ", "X", "O", "O", " ", " ", " ", "X"]
    print("Board (positions 0-8):")
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i + 3]))

    scores = move_scores(board)
    print("Scores for O (1 = win, 0 = draw, -1 = loss):", scores)
    print("Best move for O:", max(scores, key=scores.get))
