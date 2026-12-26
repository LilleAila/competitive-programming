import math
import sys
from collections import deque

grid = [l.strip() for l in sys.stdin.readlines()]
w = len(grid[0])
h = len(grid)

def can_move(c, t):
    match c:
        case "S" | "E" | ".":
            return True
        case "#":
            return False
        case "/":
            return t % 2 == 0
        case "\\":
            return t % 2 == 1

def solve(dirs):
    # visited = [[[False, False]] * (w+1)] * (h+1) # python is strange
    visited = [[[False, False] for _ in range(w+1)] for _ in range(h+1)]
    queue = deque([(0, 1, 1)])

    dp = [[math.inf] * (w+1) for _ in range(h+1)]
    dp[1][1] = 0

    while len(queue) > 0:
        (t, y, x) = queue.popleft()

        for dy, dx in dirs:
            # helt fantastiske variabelnavn
            tt = t + 1
            tr = tt % 2
            ty, tx = y + dy, x + dx
            if ty < 1 or ty > h or tx < 1 or tx > w:
                continue
            if visited[ty][tx][tr]:
                continue
            tc = grid[ty-1][tx-1]
            if can_move(tc, tt):
                visited[ty][tx][tr] = True
                dp[ty][tx] = min(dp[ty][tx], tt)
                queue.append((t+1, ty, tx))

    return dp[h][w]

# solve once with grid-aligned moves and once more with diagonal moves allowed
a = solve([(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)])
b = solve([(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, -1), (1, 1), (-1, 1)])

print(a, b)
