import sys
MOD = 10**9 + 7
d = list(map(int, sys.stdin.read().split()))
n = d[0]; a = d[1:n + 1]
B = max(1, n.bit_length()); S = 1 << B
g = [0] * S
for x in a: g[x] += 1
for b in range(B):
    for m in range(S):
        if not m >> b & 1: g[m] += g[m | 1 << b]
# forgets the inclusion-exclusion step: prints "and is a superset of k" counts
print(' '.join(str((pow(2, g[k], MOD) - 1) % MOD) for k in range(n + 1)))
