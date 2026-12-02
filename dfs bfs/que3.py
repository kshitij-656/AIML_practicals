graph = {
    'A': ['B','C'],
    'B': ['A','D','E'],
    'C': ['A','F'],
    'D': ['B'],
    'E': ['B','F'],
    'F': ['C','E']
}

visited = []

def dfs(node):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)

        for n in graph[node]:
            dfs(n)

def bfs(start):
    visited = [start]
    queue = [start]

    while queue:
        node = queue.pop(0)
        print(node, end=" ")

        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                queue.append(n)

print("DFS:")
dfs('A')

print("\nBFS:")
bfs('A')
