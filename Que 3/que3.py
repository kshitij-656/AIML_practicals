from collections import deque
from math import inf


# Weighted graph of cities
graph = {
    'A': {'B': 10, 'C': 15, 'D': 20},
    'B': {'A': 10, 'C': 35, 'D': 25},
    'C': {'A': 15, 'B': 35, 'D': 30},
    'D': {'A': 20, 'B': 25, 'C': 30}
}

# DFS strategy for TSP
def tsp_dfs(start):
    stack = [(start, [start], 0)]
    best_path = None
    min_cost = inf

    while stack:
        curr, path, cost = stack.pop()

        # Check if all cities visited
        if len(path) == len(graph):
            total_cost = cost + graph[curr][start]
            if total_cost < min_cost:
                min_cost = total_cost
                best_path = path + [start]
            continue

        # Explore unvisited neighbors
        for nxt, weight in graph[curr].items():
            if nxt not in path:
                stack.append((nxt, path + [nxt], cost + weight))

    return best_path, min_cost

# BFS strategy for TSP
def tsp_bfs(start):
    queue = deque([(start, [start], 0)])
    best_path = None
    min_cost = inf

    while queue:
        curr, path, cost = queue.popleft()

        # Check if all cities visited
        if len(path) == len(graph):
            total_cost = cost + graph[curr][start]
            if total_cost < min_cost:
                min_cost = total_cost
                best_path = path + [start]
            continue

        # Explore unvisited neighbors
        for nxt, weight in graph[curr].items():
            if nxt not in path:
                queue.append((nxt, path + [nxt], cost + weight))

    return best_path, min_cost


def main():
    print("Available cities:", ", ".join(graph))
    start = input("Enter starting city [A]: ").strip().upper() or "A"
    while start not in graph:
        start = input("Choose A, B, C or D: ").strip().upper()

    for name, search in (("DFS", tsp_dfs), ("BFS", tsp_bfs)):
        path, cost = search(start)
        print(f"\n{name} minimum-cost tour")
        print("Route:", " -> ".join(path))
        print("Total cost:", cost)


if __name__ == "__main__":
    main()
