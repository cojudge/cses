import sys
# merges from the SLOWEST connection first (computes the sum of the fastest link on each route)
d = sys.stdin.buffer.read().split(); n = int(d[0])
e = sorted((int(d[3 + 3 * i]), int(d[1 + 3 * i]), int(d[2 + 3 * i])) for i in range(n - 1))
p = list(range(n + 1)); s = [1] * (n + 1)
def f(v):
    while p[v] != v: p[v] = p[p[v]]; v = p[v]
    return v
t = 0
for x, a, b in e:
    a, b = f(a), f(b); t += x * s[a] * s[b]; p[b] = a; s[a] += s[b]
print(t)
