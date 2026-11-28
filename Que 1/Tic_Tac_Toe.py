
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

def best_move():
    best = -1000
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best:
                best = score
                move = i

    return move

print("TIC TAC TOE")
print("You are X and Computer is O")
print("Positions are from 0 to 8")

while True:
    print_board()

    # Human move
    pos = int(input("Enter position (0-8): "))

    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid position! Try again.")
        continue

    board[pos] = "X"

    if check_winner() == "X":
        print_board()
        print("Human Wins!")
        break

    if " " not in board:
        print_board()
        print("Game Draw!")
        break

    # Computer move using Minimax
    move = best_move()
    board[move] = "O"

    print("Computer chooses position:", move)

    if check_winner() == "O":
        print_board()
        print("Computer Wins!")
        break

    if " " not in board:
        print_board()
        print("Game Draw!")
        break
