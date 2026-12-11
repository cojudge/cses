import sys
# greedy over edges in input order without propagation
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
t = [0] * (n + 1)
for i in range(m):
    a, b = int(d[2 + 2 * i]), int(d[3 + 2 * i])
    if t[a] == 0 and t[b] == 0:
        t[a], t[b] = 1, 2
    elif t[a] == 0:
        t[a] = 3 - t[b]
    elif t[b] == 0:
        t[b] = 3 - t[a]
    elif t[a] == t[b]:
        print('IMPOSSIBLE'); sys.exit()
print(' '.join(str(x or 1) for x in t[1:]))
