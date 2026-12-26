import sys
from collections import deque

nodes = set()
edges = []

for l in sys.stdin.readlines():
    u, v = l.strip().split("-")
    edges.append((u, v))
    nodes.add(u)
    nodes.add(v)

name_to_node = {b: a for a, b in enumerate(nodes)}
n = len(name_to_node)

q = deque()

start = name_to_node["HIET"]
end = name_to_node["GJEMMESTEDET"]
adj = [[] for _ in range(n)]

for u, v in edges:
    u = name_to_node[u]
    v = name_to_node[v]
    adj[u].append(v)
    adj[v].append(u)

q.append((0, start))
INF = 1000000
dist = [INF] * n
while len(q) > 0:
    l, u = q.popleft()

    for v in adj[u]:
        d = l + 1
        if d < dist[v]:
            dist[v] = d
            q.append((d, v))

print(dist[name_to_node["GJEMMESTEDET"]], sum(i < INF for i in dist) - 1)
