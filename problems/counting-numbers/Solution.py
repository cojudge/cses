import sys
from functools import lru_cache


def count_upto(x):
    """Count integers in [0, x] with no two adjacent digits equal."""
    if x < 0:
        return 0
    digits = tuple(int(ch) for ch in str(x))

    @lru_cache(maxsize=None)
    def dp(pos, prev, started, tight):
        # prev = 10 stands for "no digit placed yet" (leading zeros);
        # started tells whether a nonzero digit has appeared.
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

    return dp(0, 10, False, True)


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 2:
        return
    a, b = int(data[0]), int(data[1])
    answer = count_upto(b) - count_upto(a - 1)
    sys.stdout.write(str(answer) + "\n")


main()
