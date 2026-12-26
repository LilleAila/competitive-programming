xs = input().split(", ")

visited = set()

def manhattan(a):
    return int(a.real + a.imag)

dir = 1
pos = 0

visited.add(pos)
sword_pos = None

for x in xs:
    r = x[0]
    dir *= 1j if r == "H" else -1j

    d = int(x[1:])
    for i in range(d):
        pos += dir

        if (pos in visited) and sword_pos is None:
            sword_pos = pos

        visited.add(pos)

assert sword_pos is not None

print(manhattan(pos), manhattan(sword_pos))
