n = 4
board = [-1] * n

def safe(row, col):
    for r in range(row):
        if board[r] == col or abs(board[r] - col) == abs(r - row):
            return False
    return True

def solve(row):
    if row == n:
        return True
    for col in range(n):
        if safe(row, col):
            board[row] = col
            if solve(row + 1):
                return True
            board[row] = -1
    return False

if solve(0):
    for r in range(n):
        print(" ".join("Q" if board[r] == c else "." for c in range(n)))
else:
    print("No solution")
