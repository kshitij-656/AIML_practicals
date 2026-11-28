import heapq
from math import hypot

# Grid: 0 = free, 1 = wall
grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

# Heuristic functions
def heuristic(a, b, mode):
    if mode == "manhattan":
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    else:
        return hypot(a[0] - b[0], a[1] - b[1])

# A* pathfinding function
def astar(start, goal, mode):
    if not is_free(start) or not is_free(goal):
        return None, None, 0

    queue = [(heuristic(start, goal, mode), 0, start)]
    cost = {start: 0}
    parent = {start: None}
    explored = 0

    while queue:
        _, g, curr = heapq.heappop(queue)
        if g != cost[curr]:
            continue
        explored += 1

        if curr == goal:
            path = []
            while curr is not None:
                path.append(curr)
                curr = parent[curr]
            path.reverse()
            return path, cost[goal], explored

        # Check 4-directional neighbors
        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = curr[0] + dx, curr[1] + dy
            nxt = (nx, ny)
            if is_free(nxt):
                new_cost = cost[curr] + 1
                if nxt not in cost or new_cost < cost[nxt]:
                    cost[nxt] = new_cost
                    parent[nxt] = curr
                    priority = new_cost + heuristic(nxt, goal, mode)
                    heapq.heappush(queue, (priority, new_cost, nxt))

    return None, None, explored


def is_free(position):
    row, col = position
    return 0 <= row < len(grid) and 0 <= col < len(grid[row]) and grid[row][col] == 0


def read_position(label, default):
    while True:
        value = input(f"Enter {label} row and column [{default[0]} {default[1]}]: ")
        if not value.strip():
            return default
        try:
            row, col = map(int, value.split())
        except ValueError:
            print("Enter two integers separated by a space.")
            continue
        if is_free((row, col)):
            return row, col
        print("Choose a free cell inside the grid.")


def main():
    print("5x5 grid (0 = free, 1 = wall). Each orthogonal move costs one.")
    for row in grid:
        print(row)

    start = read_position("start", (1, 0))
    goal = read_position("goal", (4, 4))
    for mode in ("manhattan", "euclidean"):
        path, total_cost, nodes = astar(start, goal, mode)
        print(f"\n{mode.title()} heuristic")
        print("Path:", path or "No path found")
        if path:
            print("Path cost:", total_cost)
        print("Nodes explored:", nodes)


if __name__ == "__main__":
    main()
