import sys
sys.setrecursionlimit(10000)
# DFS path: valid but not shortest
d = sys.stdin.read().split()
n, m = int(d[0]), int(d[1])
g = d[2:2 + n]
s = ''.join(g)
st, en = s.index('A'), s.index('B')
seen = {st}
stack = [(st, '')]
while stack:
    c, p = stack.pop()
    if c == en:
        print('YES'); print(len(p)); print(p); sys.exit()
    r, co = divmod(c, m)
    for ok, nx, l in ((r > 0, c - m, 'U'), (r < n - 1, c + m, 'D'), (co > 0, c - 1, 'L'), (co < m - 1, c + 1, 'R')):
        if ok and nx not in seen and s[nx] != '#':
            seen.add(nx); stack.append((nx, p + l))
print('NO')
