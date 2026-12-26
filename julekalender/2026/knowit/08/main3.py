import sys
from collections import defaultdict, deque

adj: defaultdict[str, list[str]] = defaultdict(list)
for l in sys.stdin.readlines():
    u, v = l.strip().split("-")
    adj[u].append(v)
    adj[v].append(u)

q = deque()
start = "HIET"
end = "GJEMMESTEDET"

q.append((0, start))
INF = 1000000
dist = {u: INF for u in adj}
while len(q) > 0:
    l, u = q.popleft()

    for v in adj[u]:
        d = l + 1
        if d < dist[v]:
            dist[v] = d
            q.append((d, v))

distance = dist[end]
reachable = sum(i < INF for i in dist.values()) - 1
print(distance, reachable)
