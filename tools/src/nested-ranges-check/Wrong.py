import sys
d = sys.stdin.buffer.read().split()
n = int(d[0])
x = [int(v) for v in d[1:1+2*n:2]]
y = [int(v) for v in d[2:2+2*n:2]]
order = sorted(range(n), key=lambda i: x[i])
ct = [0] * n
cn = [0] * n
m = 0
for i in order:
    if m >= y[i]:
        ct[i] = 1
    m = max(m, y[i])
m = 10**18
for i in reversed(order):
    if m <= y[i]:
        cn[i] = 1
    m = min(m, y[i])
print(' '.join(map(str, cn)))
print(' '.join(map(str, ct)))
