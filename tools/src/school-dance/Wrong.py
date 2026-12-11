import sys
# greedy: each boy takes the first free girl he likes
d = sys.stdin.buffer.read().split()
n, m, k = int(d[0]), int(d[1]), int(d[2])
taken = set(); res = []; done = set()
for i in range(k):
    a, b = int(d[3 + 2 * i]), int(d[4 + 2 * i])
    if a not in done and b not in taken: done.add(a); taken.add(b); res.append((a, b))
print(len(res))
for a, b in res: print(a, b)
