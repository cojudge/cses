import sys
from math import factorial
# forgets the 1-based / 0-based conversion of k
d = sys.stdin.buffer.read().split(); t = int(d[0]); p = 1; o = []
for _ in range(t):
    ty, n = int(d[p]), int(d[p + 1])
    if ty == 1:
        k = min(int(d[p + 2]), factorial(n) - 1); p += 3; L = list(range(1, n + 1)); r = []
        for i in range(n, 0, -1):
            f = factorial(i - 1); r.append(L.pop(k // f)); k %= f
        o.append(' '.join(map(str, r)))
    else:
        perm = [int(v) for v in d[p + 2:p + 2 + n]]; p += 2 + n; L = sorted(perm); k = 0
        for i, v in enumerate(perm):
            j = L.index(v); k += j * factorial(n - 1 - i); L.pop(j)
        o.append(str(k))
print('\n'.join(o))
