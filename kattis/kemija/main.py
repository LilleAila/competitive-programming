n = int(input())
xs = [int(input()) for _ in range(n)]
sy = sum(xs)//3

ys = [0] * n

if n % 3 == 0:
    pass
elif n % 3 == 1:
    ys[0] = sy - sum(xs[2::3])
    # ys[1] = xs[1] - ys[0] # => ys[2] = 0
elif n % 3 == 2:
    pass

for i in range(2, n-1):
    ys[i] = xs[i-1] - ys[i-1] - ys[i-2]

for y in ys:
    print(y)
