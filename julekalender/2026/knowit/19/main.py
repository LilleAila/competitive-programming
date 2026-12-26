import sys
from collections import deque

stdin = sys.stdin.read().replace("\r\n", "\n").strip().split("\n\n")

keys = stdin[0].replace("\n", " ").split()[1:]
text = stdin[1]

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
result = ""
valid_key = ""

for keyword in keys:
    key = deque(keyword)
    result = ""
    for c in text:
        if c in alphabet:
            decoded = chr((ord(c) - ord(key.popleft())) % 26 + ord("A"))
            key.append(decoded)
            result += decoded
        else:
            result += c

    if "MEDALJONGEN" in result:
        valid_key = keyword
        break

vowels = sum(c in {"A","E","I","O","U","Y"} for c in result)
print(valid_key, vowels)
