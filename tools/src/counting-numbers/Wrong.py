import sys
from functools import lru_cache

# Plausible wrong solution: it never subtracts the count up to a-1, so
# it counts every good number from 0 to b instead of from a to b.
data = sys.stdin.buffer.read().split()
if len(data) >= 2:
    b = int(data[1])
    digits = tuple(int(ch) for ch in str(b))

    @lru_cache(maxsize=None)
    def dp(pos, prev, started, tight):
        if pos == len(digits):
            return 1
        limit = digits[pos] if tight else 9
        total = 0
        for d in range(limit + 1):
            nstarted = started or d != 0
            if nstarted and started and d == prev:
                continue
            nprev = d if nstarted else 10
            total += dp(pos + 1, nprev, nstarted, tight and d == limit)
        return total

    print(dp(0, 10, False, True))
