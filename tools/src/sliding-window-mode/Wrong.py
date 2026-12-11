import sys
# breaks ties towards the larger value
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1]); x = [int(v) for v in d[2:2 + n]]
vs = sorted(set(x)); ix = {v: i for i, v in enumerate(vs)}; S = 1
while S < len(vs): S *= 2
c = [0] * (2 * S); b = [0] * (2 * S)
for i in range(S): b[S + i] = i
def ch(l, dl):
    p = S + l; c[p] += dl; p //= 2
    while p:
        L, R = 2 * p, 2 * p + 1
        if c[R] >= c[L]: c[p], b[p] = c[R], b[R]
        else: c[p], b[p] = c[L], b[L]
        p //= 2
o = []
for i in range(n):
    ch(ix[x[i]], 1)
    if i >= k: ch(ix[x[i - k]], -1)
    if i >= k - 1: o.append(vs[b[1]])
print(*o)
