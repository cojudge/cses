import sys
# closes every street at the endpoint with the smaller degree
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
e = [(int(d[2 + 2 * i]), int(d[3 + 2 * i])) for i in range(m)]
deg = [0] * (n + 1)
for a, b in e: deg[a] += 1; deg[b] += 1
t = 1 if deg[1] <= deg[n] else n
c = [(a, b) for a, b in e if t in (a, b)]
print(len(c))
for a, b in c: print(a, b)
