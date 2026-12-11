import sys
# merges sizes even when the road lies inside a component
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
p = list(range(n + 1)); s = [1] * (n + 1)
def f(x):
    while p[x] != x: p[x] = p[p[x]]; x = p[x]
    return x
c, big = n, 1; o = []
for i in range(m):
    a, b = f(int(d[2 + 2 * i])), f(int(d[3 + 2 * i]))
    if a != b: p[b] = a; s[a] += s[b]; c -= 1
    else: s[a] += 1
    big = max(big, s[a]); o.append(f'{c} {big}')
print('\n'.join(o))
