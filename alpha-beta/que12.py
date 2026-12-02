def alphabeta(values, depth, alpha, beta, maximize):
    if depth == 0:
        return values[0]

    best = -999 if maximize else 999

    for v in values:
        if maximize:
            best = max(best, v)
            alpha = max(alpha, best)
        else:
            best = min(best, v)
            beta = min(beta, best)

        if alpha >= beta:
            break

    return best

leaves = [[3, 5], [2, 9],[7,6],[11,10]]

alpha, beta = -999, 999

for v in leaves:
    alpha = max(alpha, alphabeta(v, 1, alpha, beta, False))

print("Best value:", alpha)
