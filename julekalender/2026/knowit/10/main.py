import re
import sys

xs = re.split(r"\r?\n\s*\r?\n", sys.stdin.read().strip())

def extract(key, string):
    matches = re.findall(rf"(?:^|\s){re.escape(key)}:(\S*)", string)
    if len(matches) != 1:
        return None
    return matches[0]

valid_species = {"alrune", "diptam", "gjellegress", "tentakula", "bubotuber"}

complete = 0
valid = 0

for x in xs:
    art = extract("art", x)
    bed = extract("bed", x)
    år = extract("år", x)
    navn = extract("navn", x)
    print(art, bed, år, navn)

    if art is not None and bed is not None and år is not None and navn is not None:
        complete += 1

        if not (re.fullmatch(r"-?\d+", bed) and re.fullmatch(r"-?\d+", år)):
            continue

        if art in valid_species and 1 <= int(bed) <= 12 and 1000 <= int(år) <= 2026 and len(navn) >= 2:
            valid += 1

print(complete, valid)
