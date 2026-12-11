import sys
from math import comb, factorial
n = int(sys.stdin.read()); M = 10**9 + 7
# only the "k = n" (transitive) count and everything else as strongly connected: wrong
total = pow(2, n * (n - 1) // 2, M)
out = [0] * (n + 1); out[n] = factorial(n) % M; out[1] = (total - out[n]) % M if n > 1 else 1
print('\n'.join(str(out[k]) for k in range(1, n + 1)))
