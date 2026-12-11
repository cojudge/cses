import sys
d = list(map(int, sys.stdin.read().split()))
n = d[0]; a = d[1:n + 1]; out = []
for x in a:            # O(n^2) brute force: too slow
    c1 = c2 = c3 = 0
    for y in a:
        c1 += (x | y) == x; c2 += (x & y) == x; c3 += (x & y) != 0
    out.append(f'{c1} {c2} {c3}')
print('\n'.join(out))
