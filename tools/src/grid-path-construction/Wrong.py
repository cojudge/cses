import sys
d = list(map(int, sys.stdin.read().split()))
t = d[0]
# Always answers NO: wrong whenever a path exists.
out = []
for i in range(t):
    n, m, y1, x1, y2, x2 = d[1 + 6 * i: 7 + 6 * i]
    out.append('NO')
print('\n'.join(out))
