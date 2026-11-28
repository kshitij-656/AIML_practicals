
import heapq
import math

# 1. Define graph
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('E', 1)],
    'D': [('G', 3)],
    'E': [('G', 2)],
    'G': []
}

# 2. Define coordinates of nodes
coordinates = {
    'A': (0, 0),
    'B': (1, 0),
    'C': (0, 1),
    'D': (2, 0),
    'E': (1, 1),
    'G': (3, 1)
}

# 3. Manhattan distance
def manhattan(a, b):
    x1, y1 = coordinates[a]
    x2, y2 = coordinates[b]
    return abs(x1 - x2) + abs(y1 - y2)

# 4. Euclidean distance
def euclidean(a, b):
    x1, y1 = coordinates[a]
    x2, y2 = coordinates[b]
    return math.sqrt((x1-x2)**2 + (y1-y2)**2)

# 5. A* Algorithm
def astar(start, goal, heuristic):
    queue = [(heuristic(start, goal), 0, start)]
    cost = {start: 0}
    parent = {start: None}

    while queue:
        priority, current_cost, current = heapq.heappop(queue)

        if current_cost != cost[current]:
            continue

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()
            return path, cost[goal]

        for neighbor, weight in graph[current]:
            new_cost = current_cost + weight

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                parent[neighbor] = current

                new_priority = new_cost + heuristic(neighbor, goal)
                heapq.heappush(
                    queue, (new_priority, new_cost, neighbor)
                )

    return None

# 6. Run A* with both heuristics
result1 = astar('A', 'G', manhattan)
result2 = astar('A', 'G', euclidean)

# 7. Compare results
print("A* using Manhattan Distance:")
print("Path:", result1[0])
print("Cost:", result1[1])

print("\nA* using Euclidean Distance:")
print("Path:", result2[0])
print("Cost:", result2[1])

print("\nComparison:")
if result1[1] == result2[1]:
    print("Both heuristics found the same path cost.")
else:
    print("Both heuristics found different path costs.")
