import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
mv = sorted((int(d[1+2*i]), int(d[2+2*i])) for i in range(n))
c = 0; t = 0
for a, b in mv:
    if a >= t:
        c += 1; t = b
print(c)
