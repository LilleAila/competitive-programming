from collections import defaultdict

n, q = map(int, input().strip().split())

available: defaultdict[int, bool] = defaultdict(lambda: True)

for _ in range(q):
    xs =map(int, input().strip().split())
    action = next(xs)
    if action == 1:
        seat = next(xs) - 1 # 1-indexed to 0-indexed
        if available[seat]:
            available[seat] = False
            print("Ledig")
        else:
            print("Upptagen")
    elif action == 2:
        i, j = next(xs) - 1, next(xs) - 1
        if available[j]:
            available[j] = False
            available[i] = True
            print("Ledig")
        else:
            print("Upptagen")
