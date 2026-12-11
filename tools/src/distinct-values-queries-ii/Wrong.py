import sys
# forgets to repair prev[] of the old successor when a position changes value (and is O(n) per query)
d = sys.stdin.buffer.read().split()
n, q = int(d[0]), int(d[1]); x = [0] + [int(v) for v in d[2:2 + n]]
last = {}; prev = [0] * (n + 1)
for i in range(1, n + 1): prev[i] = last.get(x[i], 0); last[x[i]] = i
p = 2 + n; o = []
for _ in range(q):
    t, a, b = int(d[p]), int(d[p + 1]), int(d[p + 2]); p += 3
    if t == 2: o.append('YES' if max(prev[a:b + 1]) < a else 'NO'); continue
    x[a] = b; pr = 0
    for j in range(a - 1, 0, -1):
        if x[j] == b: pr = j; break
    prev[a] = pr
    for j in range(a + 1, n + 1):
        if x[j] == b: prev[j] = a; break
print('\n'.join(o))
