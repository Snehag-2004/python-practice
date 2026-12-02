
from collections import defaultdict, deque

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

graph = defaultdict(list)
degree = [0] * n

for i in range(e):
    u, v = map(int, input().split())

    edges.append((u, v))
    graph[u].append(v)
    graph[v].append(u)

    degree[u] += 1
    degree[v] += 1

print("Node Degrees:")

for i in range(n):
    print(i, "->", degree[i])

odd = [i for i in range(n) if degree[i] % 2 != 0]

print("Odd Degree Nodes:", odd)

# Check connectivity of non-isolated vertices
visited = set()
start = next((i for i in range(n) if degree[i] > 0), None)

if start is not None:
    queue = [start]
    visited.add(start)

    while queue:
        node = queue.pop()

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

connected = all(
    degree[i] == 0 or i in visited for i in range(n)
)

if connected and len(odd) in [0, 2] and e > 0:

    print("Euler Path Exists: true")

    start = odd[0] if len(odd) == 2 else start

    print("Start Node:", start)

    # Hierholzer's algorithm
    adj = [list(graph[i]) for i in range(n)]
    path = []
    stack = [start]

    while stack:
        node = stack[-1]

        if adj[node]:
            neighbor = adj[node].pop()
            adj[neighbor].remove(node)
            stack.append(neighbor)
        else:
            path.append(stack.pop())

    path.reverse()

    print("Euler Path:", " -> ".join(map(str, path)))

elif e == 0:
    print("Euler Path Exists: true")
    print("Euler Path: []")

else:
    print("Euler Path Exists: false")
