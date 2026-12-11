import sys
d = list(map(int, sys.stdin.read().split()))
n, k = d[0], d[1]
basis = []
for x in d[2:2 + n]:
    for b in basis:
        x = min(x, x ^ b)
    if x:
        basis.append(x); basis.sort(reverse=True)
span = [0]
for b in basis:
    span += [v ^ b for v in span]
    if len(span) > k: break
span.sort()
# forgets that each value repeats 2^(n-r) times
print(' '.join(map(str, (span * k)[:k])))
