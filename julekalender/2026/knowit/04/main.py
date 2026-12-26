import sys
from collections import deque

m, v, n = [int(input().split(" = ")[1]) for _ in range(3)]
input()
spells = [tuple(map(int, s.split())) for s in sys.stdin.readlines()]
n_spells = len(spells)

seen = set()
cycle_start = 0
cycle_state = (0, 0)
cycle = deque()

for i in range(n):
    s = i % n_spells

    a, b = spells[s]
    state = (s, v)

    # Early return if found by brute force (no cycle exists)
    if i == n - 1:
        print(s, v)
        sys.exit()

    if state in seen:
        cycle_start = i
        cycle_state = state
        break
    seen.add(state)
    cycle.append(state)

    v = (v * a + b) % m

# Pop states not in cycle
while cycle[0] != cycle_state:
    cycle.popleft()

n_remaining = n - cycle_start
p = len(cycle)
s, v = cycle[n_remaining % p]
print(v, p)
