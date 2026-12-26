import sys
from collections import deque

ns = [29, 43, 46, 55]
KEY = "TENACITAS"
# ns = [15, 1, 16, 28]
# KEY = "MEL"
MOD = 13

xs = [deque(l.strip().split(": ")[1]) for l in sys.stdin.readlines()]
result = ""

i = 0
while True:
    n = ns[i] % MOD
    for _ in range(n):
        if len(xs[i]) == 0:
            break
        result += xs[i].popleft()

    i = (i + 1) % 4
    if all(len(x) == 0 for x in xs):
        break

idx = result.index(KEY) + 1
rune = sum((i + 1) * (ord(x) - ord("A") + 1) for i, x in enumerate(result)) % 7

print(idx, rune)
