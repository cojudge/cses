import sys

# Plausible wrong solution: the inclusion-exclusion sum forgets the
# factor 2^t for orienting each glued block of consecutive values.
MOD = 1000000007
data = sys.stdin.buffer.read().split()
if data:
    n = int(data[0])
    from math import comb, factorial
    total = 0
    for k in range(n):
        if k == 0:
            ways = 1
        else:
            ways = sum(comb(k - 1, t - 1) * comb(n - k, t) for t in range(1, min(k, n - k) + 1))
        term = factorial(n - k) * ways
        total = total + term if k % 2 == 0 else total - term
    sys.stdout.write(str(total % MOD) + "\n")
