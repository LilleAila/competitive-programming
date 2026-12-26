import sys

intervals = []

for l in sys.stdin.readlines():
    a, b = map(int, l.strip().split()[1].split("-"))
    intervals.append((b, a))
intervals.sort()

max_t = max(b for b, _ in intervals)
prefix = [0] * (max_t + 1)
for b, a in intervals:
    prefix[a] += 1
    prefix[b] -= 1

active = 0
v = 0
max_v = 0
for t in range(max_t):
    v += prefix[t]
    max_v = max(max_v, v)
    if v > 0:
        active += 1

print(max_v, active)
