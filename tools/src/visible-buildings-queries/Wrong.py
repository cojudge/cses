import sys
# counts buildings in [a, b] that are visible from the start of the WHOLE row
d = sys.stdin.buffer.read().split()
n, q = int(d[0]), int(d[1]); h = [int(v) for v in d[2:2 + n]]
vis = [0] * (n + 1); m = 0
for i in range(n):
    vis[i + 1] = vis[i] + (h[i] > m); m = max(m, h[i])
o = []
for t in range(q):
    a, b = int(d[2 + n + 2 * t]), int(d[3 + n + 2 * t]); o.append(max(1, vis[b] - vis[a - 1]))
print('\n'.join(map(str, o)))
