DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You have `n` coin types with distinct positive integer values and an unlimited supply of each. Count the ways to form the sum `x`, where the **order** of the coins matters: for sum 9 with coins 2 and 5, the sequences 2+2+5, 2+5+2 and 5+2+2 are three different ways.

Print the count modulo 10^9+7.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` distinct integers `c[1], ..., c[n]`: the coin values.

**Output**

The number of ordered ways to form the sum `x`, modulo 10^9+7.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x ≤ 10^6
- 1 ≤ c[i] ≤ 10^6
'''

HINTS = ['Count sequences by their last coin: ways[s] = sum of ways[s - c] over all coins c. The sum loop is the outer loop.']

SAMPLES = [('3 9\n2 3 5\n', '8\n')]


def gen(rng):
    def case(n, x, hi):
        coins = rng.sample(range(1, hi + 1), n)
        return f'{n} {x}\n' + ' '.join(map(str, coins)) + '\n'
    return [
        '1 1\n1\n', '1 5\n2\n', '1 6\n2\n', '2 10\n1 2\n', '3 1\n2 3 5\n',
        case(5, 100, 20), case(10, 1000, 30), case(30, 20000, 500),
        '1 1000000\n1\n', case(100, 10**6, 10**6),
        '100 1000000\n' + ' '.join(str(i) for i in range(1, 101)) + '\n',
    ]
