import re
import sys

RELICS = {"sverd", "sverdet", "beger", "begeret", "diadem", "diademet", "medaljong", "medaljongen"}

ls = [re.sub(r"[^a-zA-ZæøåÆØÅ0-9\s]", "", l.strip()).split() for l in sys.stdin.readlines()]
print(ls)

confession = "".join(l[0][0] if len(l) > 0 else " " for l in ls)
signature = confession.split()[-1].lower()
n_relics = sum(sum(x.lower() in RELICS for x in l) for l in ls)

print(signature, n_relics)
