import math
import sys

ranges = [tuple(map(int, l.strip().split("-"))) for l in sys.stdin.readlines()]

# n = max(b for _, b in ranges)
n = math.floor(math.log10(max(b for _, b in ranges))) * 9
prime = [True] * (n + 1)
prime[0] = prime[1] = False

for i in range(2, math.isqrt(n) + 1):
    if prime[i]:
        for j in range(i * i, n+1, i):
            prime[j] = False

r = 0
max_p = 0

for a, b in ranges:
    for x in range(a, b+1):
        cross_sum = sum(map(int, str(x)))
        if x % cross_sum == 0:
            r += 1
            if prime[cross_sum]:
                max_p = max(max_p, x)

print(r, max_p)
