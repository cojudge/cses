import sys
n = int(sys.stdin.read()); M = 10**9 + 7
# counts permutations by cycles (Stirling numbers) only: ignores the trees
st = [1] + [0] * n
for j in range(1, n + 1):
    st = [0] + [(st[k - 1] + (j - 1) * st[k]) % M for k in range(1, j + 1)] + [0] * (n - j)
print('\n'.join(str(st[k]) for k in range(1, n + 1)))
