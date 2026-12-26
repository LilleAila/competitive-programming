import sys
from collections import deque
from itertools import cycle

bases = cycle([67, 95, 36, 77])
# bases = cycle([20, 18, 8, 36])
xs = [int(l.strip()) for l in sys.stdin.readlines()]

def format_base(n: int, base: int):
    digits = deque()
    r = n
    while r > 0:
        v = r % base
        r //= base
        digits.appendleft(v)
    return list(digits)

palindromes = 0
digits_sum = 0

for x in xs:
    base = next(bases) % 17 + 2
    digits = format_base(x, base)

    if digits == digits[::-1]:
        palindromes += 1
    digits_sum += sum(digits)

print(palindromes, digits_sum % 9)
