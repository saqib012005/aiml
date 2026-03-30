def sStarAlgo(start_node, stop_node):
    open_set = set(start_node)
    closed_set = set()
    g = {}  # Stores distance from starting node
    parents = {}  # Stores parent nodes for path reconstruction

    g[start_node] = 0
    parents[start_node] = start_node

    while len(open_set) > 0:
        n = None

        # Find node with lowest f() value
        for v in open_set:
            if n is None or g[v] + heuristic(v) < g[n] + heuristic(n):
                n = v

        if n == stop_node or Graph_nodes[n] is None:
            pass
        else:
            for (m, weight) in get_neighbors(n):
                if m not in open_set and m not in closed_set:
                    open_set.add(m)
                    parents[m] = n
                    g[m] = g[n] + weight
                else:
                    if g[m] > g[n] + weight:
                        g[m] = g[n] + weight
                        parents[m] = n
                        if m in closed_set:
                            closed_set.remove(m)
                            open_set.add(m)

        if n is None:
            print("Path does not exist!")
            return None

        if n == stop_node:
            path = []
            while parents[n] != n:
                path.append(n)
                n = parents[n]
            path.append(start_node)
            print("Path found!", path)
            return path

        open_set.remove(n)
        closed_set.add(n)

    print("Path does not exist!")
    return None

# Function to get neighbors of a node
def get_neighbors(v):
    return Graph_nodes.get(v, None)

# Heuristic function
def heuristic(n):
    H_dist = {
        'A': 1,
        'B': 1,
        'C': 1,
        'D': 1,
        'E': 1,
        'F': 1,
        'G': 1
    }
    return H_dist.get(n, float('inf'))

# Define a different graph
Graph_nodes = {
    'A': [('B', 2), ('C', 5)],
    'B': [('D', 4), ('E', 3)],
    'C': [('F', 0), ('G', 3)],
    'D': [('H', 3)],
    'E': [('G', 3)],
    'F': [('G', 5)],
    'G': [('H', 1)]
}

sStarAlgo('A', 'G')