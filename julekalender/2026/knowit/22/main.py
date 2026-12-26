import sys
from collections import deque

ALPHABET = "abcdefghijklmnopqrstuvwxyzæøå"
CHAR_INDEX = {c: i for i, c in enumerate(ALPHABET, start=1)}

keys = [47, 34, 52, 61]
# keys = [16, 15, 17, 30] # For test case

# Python is weird with reading input that ends in whitespace
xs = list(sys.stdin.read().replace("\r\n", "\n").replace("\n", ""))
n = len(xs)

for key in reversed(keys):
    n_rows = key % 15 + 2
    new_decoded = [""] * n # could be any string, just the same length

    rows = [deque() for _ in range(n_rows)]
    for i in range(n):
        # zigzag, map from old to new index based on this
        p = 2 * n_rows - 2
        j = i % p
        row = j if j < n_rows else p - j
        rows[row].append(i)

    i = 0
    for row in rows:
        for j in row:
            new_decoded[j] = xs[i]
            i += 1

    xs = new_decoded

decoded = "".join(xs)

longest_word = max([(len(w), w) for w in decoded.replace(".", "").split()])[1]
characters = [CHAR_INDEX[c] for k in decoded if (c := k.lower()) in CHAR_INDEX]
rune = sum(-x * (i % 2 * 2 - 1) for i, x in enumerate(characters)) % 11
print(longest_word, rune)
