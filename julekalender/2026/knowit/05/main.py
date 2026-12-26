import sys
from collections import deque

grid = [[c == "L" for c in l] for l in sys.stdin.readlines()]

h = len(grid)
w = len(grid[0])
visited = [[False for _ in range(w)] for _ in range(h)]

dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

n = 0
max_size = 0

for sy in range(h):
    for sx in range(w):
        if visited[sy][sx]:
            continue
        if not grid[sy][sx]:
            continue

        size = 1
        q = deque([(sy, sx)])
        visited[sy][sx] = True

        while len(q) > 0:
            y, x = q.popleft()
            for dy, dx in dirs:
                ty, tx = y + dy, x + dx

                if ty < 0 or ty >= h or tx < 0 or tx >= w:
                    continue
                if visited[ty][tx]:
                    continue

                if grid[ty][tx]:
                    visited[ty][tx] = True
                    size += 1
                    q.append((ty ,tx))
                else:
                    continue

        n += 1
        max_size = max(max_size, size)

print(n, max_size)
