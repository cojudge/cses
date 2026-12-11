import sys
d = sys.stdin.buffer.read().split()
n, x = int(d[0]), int(d[1])
a = list(map(int, d[2:2+n]))
s = 0; l = 0; c = 0
for r in range(n):
    s += a[r]
    while s > x and l <= r:
        s -= a[l]; l += 1
    if s == x:
        c += 1
print(c)
