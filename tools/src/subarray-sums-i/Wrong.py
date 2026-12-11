import sys
d = sys.stdin.buffer.read().split()
n, x = int(d[0]), int(d[1])
seen = {}
p = 0
c = 0
for i in range(n):
    p += int(d[2 + i])
    c += seen.get(p - x, 0)
    seen[p] = seen.get(p, 0) + 1
print(c)
