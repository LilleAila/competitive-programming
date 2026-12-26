n = int(input())
print("Yes" if sum(int(i) for i in f"{n:b}") == 1 else "No")
