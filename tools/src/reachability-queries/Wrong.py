import sys
# ignores edge directions: answers weak connectivity instead of reachability
d = sys.stdin.buffer.read().split(); n, m, q = int(d[0]), int(d[1]), int(d[2])
p = list(range(n + 1))
def f(x):
    while p[x] != x: p[x] = p[p[x]]; x = p[x]
    return x
for i in range(m):
    a, b = f(int(d[3 + 2 * i])), f(int(d[4 + 2 * i]))
    if a != b: p[a] = b
base = 3 + 2 * m
print('\n'.join('YES' if f(int(d[base + 2 * i])) == f(int(d[base + 2 * i + 1])) else 'NO' for i in range(q)))
