
board = [" " for i in range(9)]

def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner():
    win = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for i in win:
        if board[i[0]] == board[i[1]] == board[i[2]] != " ":
            return board[i[0]]

    return None

def minimax(is_max):
    winner = check_winner()

    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if " " not in board:
        return 0

    if is_max:
        best = -1000

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best = max(best, score)

        return best

    else:
        best = 1000

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best = min(best, score)

        return best

def evaluate_moves():
    scores = {}
    for position, cell in enumerate(board):
        if cell == " ":
            board[position] = "O"
            scores[position] = minimax(False)
            board[position] = " "
    return scores


def best_move(scores=None):
    if scores is None:
        scores = evaluate_moves()
    return max(scores, key=scores.get, default=-1)


def main():
    board[:] = [" "] * 9
    print("TIC TAC TOE")
    print("You are X and the computer is O. Positions run from 0 to 8.")
    print("Minimax scores for O: 1 = forced win, 0 = draw, -1 = forced loss.")

    while check_winner() is None and " " in board:
        print_board()
        try:
            position = int(input("Enter position (0-8): "))
        except ValueError:
            print("Enter a number from 0 to 8.")
            continue
        except EOFError:
            return

        if not 0 <= position <= 8 or board[position] != " ":
            print("Invalid position! Try again.")
            continue

        board[position] = "X"
        if check_winner() or " " not in board:
            break

        scores = evaluate_moves()
        move = best_move(scores)
        print("Minimax scores by position:", scores)
        print("Computer chooses position:", move)
        board[move] = "O"

    print_board()
    messages = {"X": "Human wins!", "O": "Computer wins!", None: "Game draw!"}
    print(messages[check_winner()])


if __name__ == "__main__":
    main()
