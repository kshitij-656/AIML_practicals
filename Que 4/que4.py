import heapq

# Maze: 0 = path, 1 = wall
maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

# Get valid 4-directional neighbors
def get_neighbors(pos):
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []
    for dx, dy in moves:
        nx, ny = pos[0] + dx, pos[1] + dy
        if 0 <= nx < 5 and 0 <= ny < 5 and maze[nx][ny] == 0:
            neighbors.append((nx, ny))
    return neighbors

# Breadth-First Search (BFS)
def bfs(start, goal):
    queue = [(start, [start])]
    visited = {start}
    explored = 0

    while queue:
        curr, path = queue.pop(0)
        explored += 1
        if curr == goal:
            return path, explored

        for nxt in get_neighbors(curr):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))
    return None, explored

# Depth-First Search (DFS)
def dfs(start, goal):
    stack = [(start, [start])]
    visited = {start}
    explored = 0

    while stack:
        curr, path = stack.pop()
        explored += 1
        if curr == goal:
            return path, explored

        for nxt in get_neighbors(curr):
            if nxt not in visited:
                visited.add(nxt)
                stack.append((nxt, path + [nxt]))
    return None, explored

# A* Search (Manhattan Heuristic)
def astar(start, goal):
    h = abs(start[0] - goal[0]) + abs(start[1] - goal[1])
    queue = [(h, 0, start, [start])]
    visited = set()
    explored = 0

    while queue:
        f, g, curr, path = heapq.heappop(queue)
        if curr in visited:
            continue
        visited.add(curr)
        explored += 1

        if curr == goal:
            return path, explored

        for nxt in get_neighbors(curr):
            if nxt not in visited:
                new_g = g + 1
                new_h = abs(nxt[0] - goal[0]) + abs(nxt[1] - goal[1])
                heapq.heappush(queue, (new_g + new_h, new_g, nxt, path + [nxt]))
    return None, explored

# Take start and goal input
print("5x5 Maze (0=Path, 1=Wall):")
for row in maze:
    print(row)

sx, sy = map(int, input("\nEnter start row and col (e.g. 0 0): ").split())
gx, gy = map(int, input("Enter goal row and col (e.g. 4 4): ").split())
start, goal = (sx, sy), (gx, gy)

# Compare all three algorithms
for name, func in [("BFS", bfs), ("DFS", dfs), ("A*", astar)]:
    path, explored = func(start, goal)
    print(f"\n--- {name} ---")
    if path:
        print("Path:", path)
        print("Path Length:", len(path) - 1)
        print("Nodes Explored:", explored)
    else:
        print("No path found!")