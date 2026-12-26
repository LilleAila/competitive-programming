import sys
from collections import deque


class DSU:
    def __init__(self, size):
        self.parent = list(range(size))
        self.size = [1] * size

    def find(self, u):
        if self.parent[u] == u:
            return u
        par = self.find(self.parent[u])
        self.parent[u] = par
        return par

    def unite(self, u, v):
        pu = self.find(u)
        pv = self.find(v)
        if pu == pv:
            return
        if self.size[pv] > self.size[pu]:
            pu, pv = pv, pu
        self.parent[pv] = pu
        self.size[pu] += self.size[pv]


nodes = set()
edges = []

for l in sys.stdin.readlines():
    u, v = l.strip().split("-")
    edges.append((u, v))
    nodes.add(u)
    nodes.add(v)

name_to_node = {b: a for a, b in enumerate(nodes)}
n = len(name_to_node)

dsu = DSU(n)
q = deque()
visited = [False] * n

start = name_to_node["HIET"]
end = name_to_node["GJEMMESTEDET"]
adj = [[] for _ in range(n)]

for u, v in edges:
    u = name_to_node[u]
    v = name_to_node[v]
    adj[u].append(v)
    adj[v].append(u)
    dsu.unite(u, v)


q.append((0, start))
visited[start] = True
distance = 0
while len(q) > 0:
    l, u = q.popleft()
    visited[u] = True
    if u == end:
        distance = l
        break

    for v in adj[u]:
        if not visited[v]:
            q.append((l+1, v))
            visited[v] = True

reachable = dsu.size[dsu.find(name_to_node["HIET"])] - 1

print(distance, reachable)
