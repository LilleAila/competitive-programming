n = int(input())

filled = [i == "#" for i in input().strip()]
pens = [i == "1" for i in input().strip()]

possible = True

start = None
end = 0

for i, f in enumerate(filled):
    if not f and start is not None:
        if any(pens[start:end+1]):
            start = None
        else:
            possible = False
            break

    if not f:
        continue

    if f:
        if start is None:
            start = i
        end = i

if start is not None and not any(pens[start:]):
    possible = False

print("JA" if possible else "NEJ")
