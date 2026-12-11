import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
t = sorted((int(d[2+2*i]), int(d[1+2*i])) for i in range(n))
c = 0; r = 0
for dl, a in t:
    c += a
    r += dl - c
print(r)
