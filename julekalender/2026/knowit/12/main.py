import heapq
import sys
from collections import defaultdict

adj: defaultdict[str, list[tuple[str, int]]] = defaultdict(list)

for l in sys.stdin.readlines():
    e, w = l.strip().split()
    u, v = e.split("-")
    w = int(w)
    adj[u].append((v, w))
    adj[v].append((u, w))

INF = 1_000_000_000
START = "DØREN"
END = "STILLEROMMET"
paths: defaultdict[str, int] = defaultdict(lambda: 0)
dist: defaultdict[str, int] = defaultdict(lambda: INF)
pq = []

paths[START] = 1
dist [START] = 0

heapq.heappush(pq, (0, START))

while len(pq) > 0:
    c, u = heapq.heappop(pq)
    if c > dist[u]:
        continue

    for v, w in adj[u]:
        new_c = c + w
        if new_c < dist[v]:
            dist[v] = new_c
            paths[v] = paths[u]
            heapq.heappush(pq, (new_c, v))
        elif new_c == dist[v]:
            paths[v] += paths[u]

print(dist[END], paths[END])
