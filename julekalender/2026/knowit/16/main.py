import sys

MOD = 1234567891

grid = [l.strip() for l in sys.stdin.readlines()]
h = len(grid)
w = len(grid[0])

dp = [[0 for _ in range(w + 1)] for _ in range(h + 1)]

# Using 1-indexed coordinates to avoid dealing with out of bounds indexes
dp[1][1] = 1
paths_to_star = 0

dp2 = [[0 for _ in range(w + 1)] for _ in range(h + 1)]

for y in range(1, h + 1):
    for x in range(1, w + 1):
        if y == x == 1:
            continue

        c = grid[y-1][x-1]
        if c == "#":
            continue

        dp[y][x] = (dp[y-1][x] + dp[y][x-1] + dp[y-1][x-1]) % MOD
        dp2[y][x] = (dp2[y-1][x] + dp2[y][x-1] + dp2[y-1][x-1]) % MOD

        if c == "*":
            paths_to_star = dp[y][x]
            dp2[y][x] = 1

total_paths = dp[h][w]
paths_from_star = dp2[h][w]
paths_including_star = paths_to_star * paths_from_star % MOD

print(total_paths, paths_including_star)
