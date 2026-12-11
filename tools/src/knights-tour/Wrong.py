import sys
# reads the start as (row, column) instead of (column, row)
M = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
r0, c0 = map(int, sys.stdin.read().split())
b = [[0] * 8 for _ in range(8)]
f = lambda r, c: 0 <= r < 8 and 0 <= c < 8 and b[r][c] == 0
def om(r, c):
    s = [(r + a, c + d) for a, d in M if f(r + a, c + d)]
    return sorted(s, key=lambda q: sum(f(q[0] + a, q[1] + d) for a, d in M))
r, c = r0 - 1, c0 - 1; b[r][c] = 1; p = [(r, c)]; o = [iter(om(r, c))]
while len(p) < 64:
    n = next(o[-1], None)
    if n is None: pr, pc = p.pop(); b[pr][pc] = 0; o.pop(); continue
    p.append(n); b[n[0]][n[1]] = len(p); o.append(iter(om(*n)))
print('\n'.join(' '.join(map(str, row)) for row in b))
