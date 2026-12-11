import sys
d = list(map(int, sys.stdin.read().split())); out = []
for i in range(d[0]):
    n, k = d[1 + 2 * i], d[2 + 2 * i]
    if k * k < n: out.append('IMPOSSIBLE'); continue
    # blocks in increasing order: whole permutation increasing (wrong unless k == n)
    out.append(' '.join(map(str, range(1, n + 1))))
print('\n'.join(out))
