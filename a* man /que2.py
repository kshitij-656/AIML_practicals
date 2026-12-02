# 5x5 Grid (0 = free, 1 = wall)
grid = [
    [0, 0, 0, 0, 0],
    [0, 0, 1, 1, 0],
    [0, 0, 1, 1, 0],
    [0, 0, 0, 0, 1],
    [0, 0, 1, 0, 0]
]

# Manhattan distance heuristic
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# Euclidean distance heuristic
def euclidean(a, b):
    return ((a[0] - b[0])**2 + (a[1] - b[1])**2)**0.5

# A* pathfinding function
def astar(start, goal, h):
    open_list = [(h(start, goal), start, [start])]
    visited = []

    while open_list:
        open_list.sort()
        f, current, path = open_list.pop(0)

        if current == goal:
            return path, len(visited)

        if current in visited:
            continue
        visited.append(current)

        # Check 4-directional neighbors
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            x = current[0] + dx
            y = current[1] + dy
            next_pos = (x, y)

            if 0 <= x < 5 and 0 <= y < 5 and grid[x][y] == 0 and next_pos not in visited:
                g = len(path)
                open_list.append((g + h(next_pos, goal), next_pos, path + [next_pos]))

    return None, len(visited)

# Take start and goal input
sx, sy = map(int, input("Enter start row and col (e.g. 0 0): ").split())
gx, gy = map(int, input("Enter goal row and col (e.g. 4 4): ").split())
start, goal = (sx, sy), (gx, gy)

# Run and compare both heuristics
p1, n1 = astar(start, goal, manhattan)
p2, n2 = astar(start, goal, euclidean)

print("\nManhattan Path:", p1)
print("Steps:", len(p1) - 1, "| Visited Nodes:", n1)

print("\nEuclidean Path:", p2)
print("Steps:", len(p2) - 1, "| Visited Nodes:", n2)
