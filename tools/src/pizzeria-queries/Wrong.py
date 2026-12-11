import sys
# only considers pizzerias to the left of k (and is O(n) per query)
d = sys.stdin.buffer.read().split()
n, q = int(d[0]), int(d[1]); p = [int(v) for v in d[2:2 + n]]; i = 2 + n; o = []
for _ in range(q):
    if d[i] == b'1': p[int(d[i + 1]) - 1] = int(d[i + 2]); i += 3
    else:
        k = int(d[i + 1]); i += 2; o.append(min(p[a] + k - 1 - a for a in range(k)))
print('\n'.join(map(str, o)))
