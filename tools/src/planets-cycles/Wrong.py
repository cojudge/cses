import sys
# prints only the cycle length, forgetting the tail
d = sys.stdin.buffer.read().split()
n = int(d[0]); t = [0] + [int(x) for x in d[1:n + 1]]
res = []
for s in range(1, n + 1):
    seen = {}; v = s; i = 0
    while v not in seen and i < 50:
        seen[v] = i; v = t[v]; i += 1
    res.append(i - seen.get(v, 0))
print(*res)
