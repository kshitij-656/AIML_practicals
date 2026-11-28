# Initialize 1D board
board = [' ' for _ in range(9)]

# Print the 3x3 board
def display():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
    print()

# Check if a player won
def check_win(player):
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

# Minimax algorithm to score moves
def minimax(is_max):
    if check_win('O'):
        return 1
    if check_win('X'):
        return -1
    if ' ' not in board:
        return 0

    if is_max:
        best = -100
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(False)
                board[i] = ' '
                best = max(best, score)
        return best
    else:
        best = 100
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(True)
                board[i] = ' '
                best = min(best, score)
        return best

# Find best move for AI
def best_move():
    best_score = -100
    move = -1
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    return move

# Main game loop
print("You are X, Computer is O. Positions 0-8")
display()

while True:
    # Take human move
    pos = int(input("Enter position (0-8): "))
    if pos < 0 or pos > 8 or board[pos] != ' ':
        print("Invalid move! Try again.")
        continue
    board[pos] = 'X'
    display()

    if check_win('X'):
        print("You Win!")
        break
    if ' ' not in board:
        print("Draw!")
        break

    # Make AI move
    move = best_move()
    board[move] = 'O'
    print("Computer chooses:", move)
    display()

    if check_win('O'):
        print("Computer Wins!")
        break
    if ' ' not in board:
        print("Draw!")
        break