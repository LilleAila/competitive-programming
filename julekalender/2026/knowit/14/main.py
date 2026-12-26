MOD, n = [int(input().strip().split()[-1]) for _ in range(2)]

xs, cs = [list(map(int, input().strip().split(" = ")[-1].split())) for _ in range(2)]
k = len(xs)
a = [x % MOD for x in xs]

def mat_mul(A, B, mod):
    n, m, p = len(A), len(B[0]), len(B)
    out = [[0] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        for k in range(p):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                out_i = out[i]
                for j in range(m):
                    out_i[j] = (out_i[j] + aik * Bk[j]) % mod
    return out


def mat_pow(A, exp, mod):
    size = len(A)
    res = [[1 if i == j else 0 for j in range(size)] for i in range(size)]
    base = [row[:] for row in A]
    while exp > 0:
        if exp & 1:
            res = mat_mul(res, base, mod)
        base = mat_mul(base, base, mod)
        exp >>= 1
    return res

prefix = []
running = 0
for x in a:
    running = (running + x) % MOD
    prefix.append(running)

if n < k:
    print(a[n], prefix[n])
    raise SystemExit

# Extend iteratively up to index k - 1 if needed (usually already k == 8)
while len(a) < k:
    nxt = sum(cs[j] * a[-1 - j] for j in range(len(cs))) % MOD
    a.append(nxt)
    running = (running + nxt) % MOD
    prefix.append(running)

# Build (k + 1) x (k + 1) augmented companion matrix
size = k + 1
T = [[0] * size for _ in range(size)]
for j in range(k):
    T[0][j] = cs[j] % MOD
for i in range(1, k):
    T[i][i - 1] = 1

T[k][0] = cs[0] % MOD
for j in range(1, k):
    T[k][j] = cs[j] % MOD
T[k][k] = 1

# v0 = [a[k-1], a[k-2], ..., a[0], S[k-1]]^T
v0 = [[a[k - 1 - i]] for i in range(k)] + [[prefix[k - 1]]]

powered = mat_pow(T, n - (k - 1), MOD)
vn = mat_mul(powered, v0, MOD)

print(vn[0][0] % MOD, vn[k][0] % MOD)
