import sys
d = sys.stdin.buffer.read().split()
n, x = int(d[0]), int(d[1])
a = list(map(int, d[2:2+n]))
seen = {}
for i in range(n):
    for j in range(i + 1, n):
        q = seen.get(x - a[i] - a[j])
        if q is not None:
            print(q[0] + 1, q[1] + 1, i + 1, j + 1)
            sys.exit()
    for j in range(i + 1, n):
        seen[a[i] + a[j]] = (i, j)
print("IMPOSSIBLE")
