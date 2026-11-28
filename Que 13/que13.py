# The list stores the column of each queen, one row at a time.

# 1. Solve with backtracking
def backtracking(n):
    board = []

    def place(row):
        if row == n:
            return True

        for col in range(n):
            safe = all(col != chosen and abs(col - chosen) != row - old_row
                       for old_row, chosen in enumerate(board))
            if safe:
                board.append(col)
                if place(row + 1):
                    return True
                board.pop()

        return False

    return board if place(0) else None


# 2. Solve with branch and bound
def branch_and_bound(n):
    board = []
    columns, diagonal1, diagonal2 = set(), set(), set()

    def safe(row, col):
        return col not in columns and row - col not in diagonal1 and row + col not in diagonal2

    def place(row):
        if row == n:
            return True

        # A row with no safe square cannot contribute a queen.
        possible_rows = sum(any(safe(r, c) for c in range(n)) for r in range(row, n))
        if row + possible_rows < n:
            return False

        for col in range(n):
            if safe(row, col):
                board.append(col)
                columns.add(col)
                diagonal1.add(row - col)
                diagonal2.add(row + col)

                if place(row + 1):
                    return True

                board.pop()
                columns.remove(col)
                diagonal1.remove(row - col)
                diagonal2.remove(row + col)

        return False

    return board if place(0) else None


# 3. Display both solutions for four queens
def show(board):
    if board is None:
        print("No solution exists.")
        return

    for queen in board:
        print(" ".join("Q" if col == queen else "." for col in range(len(board))))


if __name__ == "__main__":
    n = 4
    print("Backtracking:")
    show(backtracking(n))
    print("\nBranch and Bound:")
    show(branch_and_bound(n))
