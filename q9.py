# Write a program to implement Dijkstra’s Algorithm.

import heapq

def dijkstra(graph, start):
    # Distance dictionary: shortest known distance from start to each node
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    # Min-heap priority queue
    pq = [(0, start)]  # (distance, node)

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        # Skip if we already found a better path
        if current_dist > distances[current_node]:
            continue

        # Explore neighbors
        for neighbor, weight in graph[current_node]:
            distance = current_dist + weight

            # If a shorter path is found
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances


# Example graph (adjacency list)
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 5), ('D', 10)],
    'C': [('D', 3)],
    'D': []
}

start_node = 'A'
result = dijkstra(graph, start_node)

print("Shortest distances from node", start_node)
for node, dist in result.items():
    print(node, ":", dist)
