import sys
# gives up (-1) whenever a column has no pivot, even if the system is consistent
P = 10**9 + 7
d = sys.stdin.buffer.read().split(); n, m = int(d[0]), int(d[1])
a = [[int(v) for v in d[2 + i * (m + 1):2 + (i + 1) * (m + 1)]] for i in range(n)]
r = 0; piv = []
for c in range(m):
    s = next((i for i in range(r, n) if a[i][c]), None)
    if s is None: print(-1); sys.exit()
    a[r], a[s] = a[s], a[r]; iv = pow(a[r][c], P - 2, P); a[r] = [v * iv % P for v in a[r]]
    for i in range(n):
        if i != r and a[i][c]:
            f = a[i][c]; a[i] = [(x - f * y) % P for x, y in zip(a[i], a[r])]
    piv.append(c); r += 1
    if r == n: break
if any(a[i][m] for i in range(r, n)) or len(piv) < m: print(-1); sys.exit()
x = [0] * m
for i, c in enumerate(piv): x[c] = a[i][m]
print(*x)
