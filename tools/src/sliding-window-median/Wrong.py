import sys
# uses the upper median for even k
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1]); x = [int(v) for v in d[2:2 + n]]
vs = sorted(set(x)); rk = {v: i + 1 for i, v in enumerate(vs)}; m = len(vs); t = [0] * (m + 1)
def add(i, dl):
    while i <= m: t[i] += dl; i += i & -i
def kth(q):
    p = 0; s = 1 << m.bit_length()
    while s:
        if p + s <= m and t[p + s] < q: p += s; q -= t[p]
        s >>= 1
    return p + 1
o = []
for i in range(n):
    add(rk[x[i]], 1)
    if i >= k: add(rk[x[i - k]], -1)
    if i >= k - 1: o.append(vs[kth(k // 2 + 1) - 1])
print(*o)
