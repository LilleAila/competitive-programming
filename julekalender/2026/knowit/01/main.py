import sys

xs = sys.stdin.read().splitlines()

ns = [0] * 5

egenskaper = [
    ["modig", "dristig", "ridderlig"],
    ["lojal", "tålmodig", "rettferdig"],
    ["klok", "vittig", "lærevillig"],
    ["ambisiøs", "listig", "stolt"]
]

hs = {
    "Griffing": 0,
    "Håsblås": 1,
    "Ravnklo": 2,
    "Smygard": 3,
}

for x in xs:
    y = x.split(": ")[1]
    ms = [0] * 5

    zs = y.split(" (")[0].split(", ")
    for z in zs:
        for i, es in enumerate(egenskaper):
            if z in es:
                ms[i] += 1

    best_i, best_m = max(enumerate(ms), key=lambda x: x[1])
    if ms.count(best_m) > 1:
        tied = [i for i in range(4) if ms[i] == best_m]
        if "(" in x:
            h = x.split()[-1].replace(")", "")
            h_i = hs[h]
            if h_i in tied:
                ns[h_i] += 1
            else:
                ns[4] += 1
        else:
            ns[4] += 1
    else:
        ns[best_i] += 1

print(" ".join(map(str, ns)))
