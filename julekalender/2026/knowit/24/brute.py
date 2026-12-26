import math
import sys

lights = [tuple(map(int, l.split())) for l in sys.stdin.readlines()]
relics = [(5, 23), (7, 30), (9, 42), (11, 37)]
eqs = sorted(set(lights + relics), reverse=True)
period = math.lcm(*(p for p, _ in eqs))

for t in range(eqs[0][1], period, eqs[0][0]):
    if all((t - rem) % mod == 0 for mod, rem in eqs):
        print(t, t + period)
        break
