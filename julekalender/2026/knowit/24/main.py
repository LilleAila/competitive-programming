import math
import sys

lights = [tuple(map(int, l.split())) for l in sys.stdin.readlines()]
relics = [(5, 23), (7, 30), (9, 42), (11, 37)]
eqs = lights + relics

t = 0
period = 1

for mod, rem in eqs:
    rem %= mod
    g = math.gcd(period, mod)

    step_red = period // g
    mod_red = mod // g
    diff = ((rem - t) // g) % mod_red
    k = (diff * pow(step_red, -1, mod_red)) % mod_red

    t += period * k
    period = math.lcm(period, mod)

print(t, t + period)
