import sys
# forgets that the empty prefix is allowed: answer can come out negative (and it is O(n) per query)
d = sys.stdin.buffer.read().split()
n, q = int(d[0]), int(d[1]); x = [int(v) for v in d[2:2 + n]]; p = 2 + n; o = []
for _ in range(q):
    t, a, b = int(d[p]), int(d[p + 1]), int(d[p + 2]); p += 3
    if t == 1: x[a - 1] = b; continue
    s = 0; best = -10**30
    for v in x[a - 1:b]:
        s += v; best = max(best, s)
    o.append(best)
print('\n'.join(map(str, o)))
