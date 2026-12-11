DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You write the positive integers `1, 2, 3, ...` in order on a computer. Each key `0`–`9` may be pressed at most `n` times in total during the whole process (leading zeros are never written). Writing stops when the next number would require pressing some key more than `n` times. Print the last number completely written.

**Input**

- The only input line contains `n`.

**Output**

Print the last number that can be written.

**Constraints:**

- 1 ≤ n ≤ 10^18
'''

HINTS = ['Binary search the last writable number m (at most 10n, since the units digit 1 alone appears at least once every ten numbers). Counting occurrences of a digit in 1..m is a per-position formula.']

SAMPLES = [('5\n', '12\n')]


def gen(rng):
    tests = [f'{n}\n' for n in (1, 2, 5, 10, 100, 999)]
    for _ in range(3):
        tests.append(f'{rng.randint(1, 10 ** 18)}\n')
    # One maximum-size test.
    tests.append('1000000000000000000\n')
    return tests


def count_digit(m, d):
    """Occurrences of digit d in the decimal writing of 1..m."""
    if m <= 0:
        return 0
    count = 0
    factor = 1
    while factor <= m:
        higher = m // (factor * 10)
        cur = (m // factor) % 10
        lower = m % factor
        if d == 0:
            if higher:
                if cur == 0:
                    count += (higher - 1) * factor + lower + 1
                else:
                    count += higher * factor
        else:
            if cur > d:
                count += (higher + 1) * factor
            elif cur == d:
                count += higher * factor + lower + 1
            else:
                count += higher * factor
        factor *= 10
    return count


def solve(inp):
    n = int(inp.split()[0])
    lo, hi = 0, 10 * n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if all(count_digit(mid, d) <= n for d in range(10)):
            lo = mid
        else:
            hi = mid - 1
    return f'{lo}\n'
