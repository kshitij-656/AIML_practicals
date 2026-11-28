# Alpha-Beta pruning on a two-player game tree with 8 leaves
def alpha_beta(depth, node_index, is_max, values, alpha, beta):
    # Base case: reached a leaf node
    if depth == 3:
        return values[node_index]

    if is_max:
        best = float('-inf')
        for i in range(2):
            val = alpha_beta(depth + 1, node_index * 2 + i, False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best
    else:
        best = float('inf')
        for i in range(2):
            val = alpha_beta(depth + 1, node_index * 2 + i, True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)
            if alpha >= beta:
                break
        return best


# Take 8 leaf node values from user
print("Enter 8 leaf node values separated by space (or press Enter for default):")
raw = input("Values (e.g. 8 6 7 5 2 9 4 1): ").strip()

if raw:
    try:
        values = list(map(int, raw.split()))
    except ValueError:
        raise SystemExit("Enter 8 integers separated by spaces.")
else:
    values = [8, 6, 7, 5, 2, 9, 4, 1]

if len(values) != 8:
    raise SystemExit("Enter exactly 8 leaf values.")

# Run Alpha-Beta search
alpha = float('-inf')
beta = float('inf')
result = alpha_beta(0, 0, True, values, alpha, beta)

print("\nLeaf Node Values:", values)
print("Optimal Value:", result)
