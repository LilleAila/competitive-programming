xs = input().split(", ")

visited = set()

def add_dir(a, b):
    return (a[0] + b[0], a[1] + b[1])

def manhattan(a):
    return abs(a[0]) + abs(a[1])

dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
dir = 0
pos = (0, 0)

visited.add(pos)
sword_pos = None
final_pos = pos

for x in xs:
    r = x[0]
    if r == "V":
        dir = (dir - 1) % 4
    else:
        dir = (dir + 1) % 4

    d = int(x[1:])
    for i in range(d):
        pos = add_dir(pos, dirs[dir])
        final_pos = pos

        if (pos in visited) and sword_pos is None:
            sword_pos = pos

        visited.add(pos)

assert sword_pos is not None

print(manhattan(final_pos), manhattan(sword_pos))
