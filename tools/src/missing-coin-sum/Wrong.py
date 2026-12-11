import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
c = list(map(int, d[1:1+n]))
r = 0
for v in c:
    if v > r + 1:
        break
    r += v
print(r + 1)
