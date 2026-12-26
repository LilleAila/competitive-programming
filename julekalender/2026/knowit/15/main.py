import sys
from itertools import permutations

problems = sys.stdin.read().replace("\r\n", "\n").strip().split("\n\n")

N = 6

SUBJECTS = [
    "runestudenten",
    "formelstudenten",
    "astronomistudenten",
    "talmagistudenten",
    "alkymistudenten",
    "eliksirstudenten",
]

PETS = [
    "katteeieren",
    "ugleeieren",
    "paddeeieren",
    "ravneeieren",
    "salamandereieren",
    "rotteeieren",
]

DRINKS = [
    "tedrikkeren",
    "kaffedrikkeren",
    "smørøldrikkeren",
    "gresskarsaftdrikkeren",
    "kakaodrikkeren",
    "melkedrikkeren",
]

perms = list(permutations(range(N))) # person index -> box index

def check(a, relation, b, positions):
    if a not in positions:
        return True # skip if a not included

    if relation == "sitter i bås":
        return positions[a] == int(b) - 1
    if relation == "sitter ikke i bås":
        return positions[a] != int(b) - 1

    if b not in positions:
        return True # also skip now if b not included

    pa, pb = positions[a], positions[b]
    if relation == "sitter i samme bås som":
        return pa == pb
    if relation == "sitter ikke i samme bås som":
        return pa != pb
    if relation == "sitter rett til venstre for":
        return pa == pb - 1
    if relation == "sitter et sted til venstre for":
        return pa < pb
    if relation == "sitter ved siden av":
        return abs(pa - pb) == 1

    raise ValueError("wtf")

def brute_force(ls: list[tuple[str, str, str]]):
    for perm_subject in perms:
        positions_subject = {SUBJECTS[perm_subject[i]]: i for i in range(N)}
        if not all(check(*l, positions_subject) for l in ls):
            continue

        for perm_pet in perms:
            positions_pet = {PETS[perm_pet[i]]: i for i in range(N)}
            positions2 = {**positions_subject, **positions_pet}
            if not all(check(*l, positions2) for l in ls):
                continue

            for perm_drink in perms:
                positions_drink = {DRINKS[perm_drink[i]]: i for i in range(N)}
                positions3 = {**positions2, **positions_drink}
                if not all(check(*l, positions3) for l in ls):
                    continue

                return positions3

    raise ValueError("wtf (2)")


codes_sum = 0
tea = 0

for i, p in enumerate(problems):
    print("Problem", i)
    ls = [(xs[0].lower(), " ".join(xs[1:-1]), xs[-1][:-1]) for xs in [l.split() for l in p.strip().splitlines()[1:]]]
    positions = brute_force(ls)

    code = int(f"{positions["formelstudenten"]+1}{positions["runestudenten"]+1}{positions["alkymistudenten"]+1}{positions["talmagistudenten"]+1}")
    codes_sum += code

    if positions["runestudenten"] == positions["tedrikkeren"]:
        tea += 1

print(codes_sum, tea)
