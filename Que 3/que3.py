# Undirected graph using adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B', 'H'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C'],
    'H': ['D']
}

# Recursive Depth-First Search (DFS)
def dfs(graph, vertex, visited=None):
    if visited is None:
        visited = set()

    visited.add(vertex)
    result = [vertex]

    for neighbour in graph[vertex]:
        if neighbour not in visited:
            result.extend(dfs(graph, neighbour, visited))

    return result

# Breadth-First Search (BFS) using queue
def bfs(graph, start):
    visited = {start}
    queue = [start]
    result = []

    while queue:
        vertex = queue.pop(0)
        result.append(vertex)

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return result

# Take starting node input from user
print("Available vertices:", list(graph.keys()))
start = input("Enter starting vertex (e.g. A): ").strip().upper()

# Run and print traversals
if start in graph:
    print("\nDFS Traversal:", dfs(graph, start))
    print("BFS Traversal:", bfs(graph, start))
else:
    print("Invalid vertex!")