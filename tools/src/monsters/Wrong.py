import sys
from collections import deque
# ignores the monsters' movement: only avoids cells that start with a monster
d = sys.stdin.read().split()
n, m = int(d[0]), int(d[1])
s = ''.join(d[2:2 + n])
st = s.index('A')
how = {st: ''}
q = deque([st])
while q:
    c = q.popleft()
    r, co = divmod(c, m)
    if r in (0, n - 1) or co in (0, m - 1):
        p = []
        while c != st:
            l = how[c]; p.append(l); c -= {'U': -m, 'D': m, 'L': -1, 'R': 1}[l]
        p = ''.join(reversed(p)); print('YES'); print(len(p)); print(p); sys.exit()
    for nx, l in ((c - m, 'U'), (c + m, 'D'), (c - 1, 'L'), (c + 1, 'R')):
        if nx not in how and s[nx] == '.':
            how[nx] = l; q.append(nx)
print('NO')
