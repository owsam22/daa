# BFS to print all nodes reachable from a given starting node in a directed graph

from collections import deque

def bfs_reachable(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    print("Reachable nodes from", start, ":")

    while queue:
        node = queue.popleft()
        print(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


# -------------------------
# Example Directed Graph
# -------------------------
graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': ['C'],
    'E': []
}

start_node = 'A'
bfs_reachable(graph, start_node)