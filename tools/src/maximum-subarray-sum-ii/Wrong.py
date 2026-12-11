import sys
d = sys.stdin.buffer.read().split()
n, a, b = int(d[0]), int(d[1]), int(d[2])
p = [0] * (n + 1)
for i in range(n):
    p[i + 1] = p[i] + int(d[3 + i])
best = None
mn = None
for i in range(a, n + 1):
    j = p[i - a]
    mn = j if mn is None else min(mn, j)
    v = p[i] - mn
    if best is None or v > best:
        best = v
print(best)
