# Minimum Cost Spanning Tree using Kruskal's Algorithm

# Disjoint Set (Union-Find) implementation
class DisjointSet:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}

    def find(self, v):
        if self.parent[v] != v:
            self.parent[v] = self.find(self.parent[v])  # Path compression
        return self.parent[v]

    def union(self, u, v):
        root1 = self.find(u)
        root2 = self.find(v)

        if root1 != root2:
            # Union by rank
            if self.rank[root1] < self.rank[root2]:
                self.parent[root1] = root2
            elif self.rank[root1] > self.rank[root2]:
                self.parent[root2] = root1
            else:
                self.parent[root2] = root1
                self.rank[root1] += 1


def kruskal(graph_edges):
    # graph_edges → list of tuples: (weight, u, v)

    # Extract all vertices
    vertices = set()
    for w, u, v in graph_edges:
        vertices.add(u)
        vertices.add(v)

    # Sort edges by weight
    graph_edges.sort()

    ds = DisjointSet(vertices)
    mst = []
    mst_cost = 0

    for weight, u, v in graph_edges:
        # If u and v are in different sets, include the edge
        if ds.find(u) != ds.find(v):
            ds.union(u, v)
            mst.append((u, v, weight))
            mst_cost += weight

    print("Edges in Minimum Cost Spanning Tree:")
    for u, v, w in mst:
        print(f"{u} -- {v}  (weight = {w})")

    print("Total Minimum Cost:", mst_cost)


# ------------------------------
# Example Graph Edges (u, v, w)
# ------------------------------
edges = [
    (4, 'A', 'B'),
    (8, 'A', 'H'),
    (11, 'B', 'C'),
    (8, 'B', 'H'),
    (7, 'H', 'I'),
    (2, 'H', 'G'),
    (7, 'G', 'F'),
    (6, 'C', 'F'),
    (4, 'C', 'D'),
    (14, 'C', 'I'),
    (10, 'D', 'E'),
    (2, 'D', 'F'),
    (1, 'E', 'F'),
    (6, 'G', 'I')
]

kruskal(edges)
