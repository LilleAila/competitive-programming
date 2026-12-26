import sys

xs = [(*a, b) for b, a in enumerate(sorted([(int(w), i, n) for i, (n, w) in enumerate([tuple(l.strip().rsplit(maxsplit=1)) for l in sys.stdin.readlines()])]))]

TARGET = 1224
target = xs[TARGET - 1][2].lower()

diffs = sum(abs(a - b) for _, a, _, b in xs)

print(target, diffs)
