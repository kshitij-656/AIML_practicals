# Adjacency map of regions (Australia map)
graph = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q':  ['NT', 'SA', 'NSW'],
    'NSW':['Q', 'SA', 'V'],
    'V':  ['SA', 'NSW'],
    'T':  []
}

# Check if assigning color is valid
def is_safe(node, color, assigned):
    for neighbor in graph[node]:
        if neighbor in assigned and assigned[neighbor] == color:
            return False
    return True

# Pick uncolored region with fewest valid colors (MRV)
def select_mrv_node(assigned, colors):
    best_node = None
    min_options = 999

    for node in graph:
        if node not in assigned:
            valid_count = 0
            for c in colors:
                if is_safe(node, c, assigned):
                    valid_count += 1
            if valid_count < min_options:
                min_options = valid_count
                best_node = node
    return best_node

# Backtracking search with MRV
def map_coloring(assigned, colors):
    if len(assigned) == len(graph):
        return True

    node = select_mrv_node(assigned, colors)
    for c in colors:
        if is_safe(node, c, assigned):
            assigned[node] = c
            if map_coloring(assigned, colors):
                return True
            del assigned[node]

    return False

# Take colors from user
print("Regions to color:", list(graph.keys()))
raw = input("Enter colors separated by space (e.g. Red Green Blue): ")
colors = raw.split()

# Solve and display result
assigned = {}
if map_coloring(assigned, colors):
    print("\nMap Colouring Solution:")
    for region in graph:
        print(region, "->", assigned[region])
else:
    print("\nNo valid colouring possible with these colors!")