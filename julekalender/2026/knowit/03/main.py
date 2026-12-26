# oops i forgot that moves that are nto strictly towards the bottom left are also allowed so DP won't work..
import sys

ceil_even = lambda x: x if x % 2 == 0 else x+1
ceil_odd = lambda x: x if x % 2 == 1 else x+1

grid = [l.strip() for l in sys.stdin.readlines()]
# print(grid)

w = len(grid[0])
h = len(grid)

# Only grid-aligned moves
dp1 = [[1000000] * (w+1) for _ in range(h+1)]
dp1[1][1] = 0

# Also diagonal moves
dp2 = [[1000000] * (w+1) for _ in range(h+1)]
dp2[1][1] = 0

for y in range(1, h + 1):
    for x in range(1, w + 1):
        c = grid[y-1][x-1]

        match c:
            case "S":
                continue
            case "E":
                dp1[y][x] = min(dp1[y][x], dp1[y-1][x] + 1, dp1[y][x-1] + 1)
                dp2[y][x] = min(dp2[y][x], dp2[y-1][x] + 1, dp2[y][x-1] + 1, dp2[y-1][x-1] + 1)
            case ".":
                dp1[y][x] = min(dp1[y][x], dp1[y-1][x] + 1, dp1[y][x-1] + 1)
                dp2[y][x] = min(dp2[y][x], dp2[y-1][x] + 1, dp2[y][x-1] + 1, dp2[y-1][x-1] + 1)
            case "¤":
                continue
            case "/":
                dp1[y][x] = min(dp1[y][x], ceil_even(dp1[y-1][x] + 1), ceil_even(dp1[y][x-1] + 1))
                dp2[y][x] = min(dp2[y][x], ceil_even(dp2[y-1][x] + 1), ceil_even(dp2[y][x-1] + 1), ceil_even(dp2[y-1][x-1] + 1))
            case "\\":
                dp1[y][x] = min(dp1[y][x], ceil_odd(dp1[y-1][x] + 1), ceil_odd(dp1[y][x-1] + 1))
                dp2[y][x] = min(dp2[y][x], ceil_odd(dp2[y-1][x] + 1), ceil_odd(dp2[y][x-1] + 1), ceil_odd(dp2[y-1][x-1] + 1))

print(dp1[h][w], dp2[h][w])
