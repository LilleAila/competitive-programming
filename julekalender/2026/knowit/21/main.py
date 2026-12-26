import sys

valid = 0
missing_sum = 0

for l in sys.stdin.readlines():
    l = l.strip()
    xs = [10 if c == "X" else 0 if c == "?" else int(c) for c in l]

    if "X" in l and l.index("X") != len(l) - 1:
        continue

    code_sum = 0
    for i, x in enumerate(xs):
        n = x * (i+1)
        code_sum += n

    if "?" in l:
        i = l.index("?") + 1
        # Kumme sikkert her brukt tallteori i stedet, men en løkke fungerte bra nok lol
        for j in range(11):
            if (code_sum + i * j) % 11 == 0:
                missing_sum += j
                break
    else:
        if code_sum % 11 == 0:
            valid += 1

print(valid, missing_sum)
