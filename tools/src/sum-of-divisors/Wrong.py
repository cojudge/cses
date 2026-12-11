import sys
from math import isqrt

# Plausible wrong solution: compute sigma(n) for the single given n
# instead of the sum of sigma(i) for i = 1..n.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += d
            if d * d != n:
                total += n // d
        d += 1
    sys.stdout.write(str(total % MOD) + "\n")
