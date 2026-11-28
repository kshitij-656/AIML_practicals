import heapq
import math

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
        return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

# A* pathfinding function
def astar(start, goal, mode):
    queue = [(heuristic(start, goal, mode), 0, start)]
    cost = {start: 0}
    parent = {start: None}
    explored = 0

    while queue:
        f, g, curr = heapq.heappop(queue)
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
            if 0 <= nx < 5 and 0 <= ny < 5 and grid[nx][ny] == 0:
                new_cost = cost[curr] + 1
                if nxt not in cost or new_cost < cost[nxt]:
                    cost[nxt] = new_cost
                    parent[nxt] = curr
                    priority = new_cost + heuristic(nxt, goal, mode)
                    heapq.heappush(queue, (priority, new_cost, nxt))

    return None, 0, explored

# Take start and goal input
print("5x5 Grid (0=Free, 1=Wall):")
for row in grid:
    print(row)

sx, sy = map(int, input("\nEnter start row and col (e.g. 0 0): ").split())
gx, gy = map(int, input("Enter goal row and col (e.g. 4 4): ").split())
start, goal = (sx, sy), (gx, gy)

# Compare both heuristics
for mode in ["manhattan", "euclidean"]:
    path, total_cost, nodes = astar(start, goal, mode)
    print(f"\n--- {mode.upper()} HEURISTIC ---")
    if path:
        print("Path:", path)
        print("Path Cost:", total_cost)
        print("Nodes Explored:", nodes)
    else:
        print("No path found!")