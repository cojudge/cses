DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You have `n` coin types with distinct positive integer values and an unlimited number of coins of each type. Find the smallest number of coins whose values add up to exactly `x`, or report that it is impossible.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` distinct integers `c[1], ..., c[n]`: the coin values.

**Output**

The minimum number of coins, or `-1` if the sum `x` cannot be formed.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x ≤ 10^6
- 1 ≤ c[i] ≤ 10^6
'''

HINTS = ['Let best[s] be the fewest coins that sum to s. Try every coin as the last one: best[s] = 1 + min(best[s - c]).']

SAMPLES = [('3 11\n1 5 7\n', '3\n')]


def gen(rng):
    def case(n, x, hi):
        coins = rng.sample(range(1, hi + 1), n)
        return f'{n} {x}\n' + ' '.join(map(str, coins)) + '\n'
    return [
        '1 1\n1\n', '1 10\n3\n', '1 9\n3\n', '2 7\n2 4\n', '3 6\n4 3 5\n',
        case(5, 100, 30), case(10, 1000, 50), case(20, 5000, 200),
        '2 999999\n2 4\n', case(100, 10**6, 10**6),
        '100 1000000\n' + ' '.join(str(i) for i in range(10000, 10000 + 100 * 3, 3)) + '\n',
        '100 1000000\n' + ' '.join(str(i) for i in range(1, 101)) + '\n',
    ]
