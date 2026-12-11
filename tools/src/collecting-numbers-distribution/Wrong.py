import sys
from math import comb
n = int(sys.stdin.read()); M = 10**9 + 7
print('\n'.join(str(comb(n - 1, k - 1) % M) for k in range(1, n + 1)))   # binomials, not Eulerian
