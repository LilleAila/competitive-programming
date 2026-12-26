n = int(input())

xs = [input().strip() for _ in range(n)]

if "nemo" in xs:
    print(xs.index("nemo") + 1)
else:
    print("hittade inte nemo :(")
