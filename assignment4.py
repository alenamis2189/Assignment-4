# fmt: off

def sssp(s, G):
    n: int = len(G)                         # Shortcut to size of graph
    no_edge = G[0][0]                       # Shortcut to absence of edge
    oo = float("inf")                       # Shortcut to infinity
    d: list = [oo for _ in range(n)]        # Assume looooong distances
    d[s] = 0                                # Source distance to itself
    bag = [s]                               # Start from source
    while len(bag) > 0:                     # While bag not empty
        u = bag.pop()                       # Take a vertex out of bag
        for v in range(n):                  # Find u's neighbors
            if G[u][v] != no_edge:          # There is an edge (u,v)
                if d[v] > d[u] + G[u][v]:   # Is edge (u,v) tense?
                    d[v] = d[u] + G[u][v]   # Relax the edge
                    bag.append(v)           # Explore v next
    return d                                # Shortest path distances

# fmt: off
graph = [
    #0   1   2   3   4   5   6   7
    [0,  5,  1,  5, 10,  0,  0,  0],  # 0
    [0,  0, 12,  5,  6,  0,  0,  0],  # 1
    [0,  0,  0,  1,  0,  0,  5,  0],  # 2
    [0,  0,  0,  0,  0,  1,  5,  0],  # 3
    [0,  0,  0,  6,  0,  5,  0,  5],  # 4
    [0,  0,  0,  0,  0,  0,  1,  5],  # 5
    [0,  0,  0,  0,  0,  0,  0,  1],  # 6
    [0,  0,  0,  0,  0,  0,  0,  0],  # 7
]

def reconstruct(d: list[int], s: int, graph: list[list[int]]) -> list[int]:
    n: int = len(graph)
    no_edge: int = graph[0][0]
    p: list = []
    for _ in range(n):
        p.append(None)
    for v in range(n):
        for u in range(n):
            if graph[u][v] != no_edge:
                if d[v] == d[u] + graph[u][v]:
                    p[v] = u
                break
        return p

# Test
print(sssp(0, graph))
print(reconstruct(sssp(0, graph), 0, graph))
