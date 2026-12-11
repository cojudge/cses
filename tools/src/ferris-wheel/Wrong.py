import sys
d = sys.stdin.buffer.read().split()
n, x = int(d[0]), int(d[1])
w = sorted(map(int, d[2:2+n]))
i = 0
g = 0
while i < n:
    if i + 1 < n and w[i] + w[i+1] <= x:
        i += 2
    else:
        i += 1
    g += 1
print(g)
