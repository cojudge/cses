import sys
# greedy: satisfy each member's first wish unless it contradicts an earlier choice
d = sys.stdin.buffer.read().split()
n, m = int(d[0]), int(d[1])
val = [None] * (m + 1)
for i in range(n):
    s1, x1, s2, x2 = d[2 + 4 * i:6 + 4 * i]
    x1, x2 = int(x1), int(x2); w1, w2 = s1 == b'+', s2 == b'+'
    if val[x1] == w1 or val[x2] == w2: continue
    if val[x1] is None: val[x1] = w1
    elif val[x2] is None: val[x2] = w2
    else: print('IMPOSSIBLE'); sys.exit()
print(' '.join('+' if v else '-' for v in val[1:]))
