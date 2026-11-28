# 1. Create an undirected graph
from collections import deque

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"]
}


# 2. Depth-first search uses recursion
def dfs(graph, vertex, visited):
    visited.add(vertex)
    order = [vertex]

    for neighbor in graph[vertex]:
        if neighbor not in visited:
            order.extend(dfs(graph, neighbor, visited))

    return order


# 3. Breadth-first search uses a queue
def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


# 4. Traverse the graph from A
if __name__ == "__main__":
    print("DFS Traversal:", dfs(graph, "A", set()))
    print("BFS Traversal:", bfs(graph, "A"))
