# Topological Sorting of a Directed Acyclic Graph (DAG)
# Using Kahn's Algorithm (BFS-based approach)

from collections import deque

def topological_sort(graph):
    # Step 1: Compute indegree of each vertex
    indegree = {node: 0 for node in graph}

    for node in graph:
        for neighbor in graph[node]:
            indegree[neighbor] += 1

    # Step 2: Collect all nodes with 0 indegree
    queue = deque([node for node in graph if indegree[node] == 0])

    topo_order = []

    # Step 3: Process the queue
    while queue:
        node = queue.popleft()
        topo_order.append(node)

        # Reduce indegree of neighbors
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)

    # If topo_order doesn’t include all nodes → graph has a cycle
    if len(topo_order) != len(graph):
        print("Graph has a cycle. Topological ordering not possible.")
    else:
        print("Topological Order:", topo_order)


# -------------------------
# Example Graph (DAG)
# -------------------------
graph = {
    'A': ['C'],
    'B': ['C', 'D'],
    'C': ['E'],
    'D': ['F'],
    'E': ['H', 'F'],
    'F': ['G'],
    'G': [],
    'H': []
}

topological_sort(graph)
