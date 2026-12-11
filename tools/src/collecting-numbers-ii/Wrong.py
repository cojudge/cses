import sys
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
arr = [0] + list(map(int, d[2:2+n]))
pos = [0] * (n + 2)
for i in range(1, n + 1):
    pos[arr[i]] = i
def bad(v):
    return 1 if 1 <= v < n and pos[v+1] < pos[v] else 0
r = 1 + sum(bad(v) for v in range(1, n))
out = []
p = 2 + n
for _ in range(m):
    a, b = int(d[p]), int(d[p+1]); p += 2
    x, y = arr[a], arr[b]
    t = [x - 1, x, y - 1, y]
    r -= sum(bad(v) for v in t)
    arr[a], arr[b] = y, x
    pos[y], pos[x] = a, b
    r += sum(bad(v) for v in t)
    out.append(r)
print('\n'.join(map(str, out)))
