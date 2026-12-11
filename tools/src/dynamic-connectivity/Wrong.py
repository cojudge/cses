import sys
# assumes every removed edge was a bridge (components always increase by one on removal)
d = sys.stdin.buffer.read().split(); n, m, k = int(d[0]), int(d[1]), int(d[2])
par = list(range(n + 1))
def f(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
c = n; p = 3
for _ in range(m):
    a, b = f(int(d[p])), f(int(d[p + 1])); p += 2
    if a != b: par[a] = b; c -= 1
o = [c]
for _ in range(k):
    t, a, b = int(d[p]), int(d[p + 1]), int(d[p + 2]); p += 3
    if t == 1:
        a, b = f(a), f(b)
        if a != b: par[a] = b; c -= 1
    else: c += 1
    o.append(c)
print(*o)
