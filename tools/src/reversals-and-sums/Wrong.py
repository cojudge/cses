import sys
# reverses with list slicing: O(n) per operation
d = sys.stdin.buffer.read().split(); n, m = int(d[0]), int(d[1]); x = [int(v) for v in d[2:2 + n]]; p = 2 + n; o = []
for _ in range(m):
    t, a, b = int(d[p]), int(d[p + 1]), int(d[p + 2]); p += 3
    if t == 1: x[a - 1:b] = x[a - 1:b][::-1]
    else: o.append(sum(x[a - 1:b]))
print('\n'.join(map(str, o)))
