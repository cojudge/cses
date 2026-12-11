import sys
d = sys.stdin.buffer.read().split()
n, k = int(d[0]), int(d[1])
v = d[2:2+n]
w = {}
l = 0
t = 0
for r in range(n):
    w[v[r]] = w.get(v[r], 0) + 1
    while len(w) > k:
        w[v[l]] -= 1
        if w[v[l]] == 0:
            del w[v[l]]
        l += 1
    if len(w) == k:
        t += r - l + 1
print(t)
