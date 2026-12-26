import sys
from itertools import cycle

phrase = input().strip()
keys = cycle(map(int, input().split()))
xs = "".join([l.strip() for l in sys.stdin.readlines()])

target_start = xs.index(phrase)
target_end = target_start + len(phrase)
xs = list(xs)

result = [];
rune = 0

for j in range(len(xs)):
    c = xs[j]
    if c == " ":
        result.append(c)
        continue

    new_char_idx = (ord(c) - ord("A") + next(keys)) % 26
    new_char = chr(ord("A") + new_char_idx)
    result.append(new_char)
    rune += new_char_idx + 1

result = "".join(result)
print(result[target_start:target_end], rune % 5)
