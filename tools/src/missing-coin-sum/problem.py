DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You have `n` coins with positive integer values. Find the smallest positive sum that cannot be formed by any subset of the coins.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`: the coin values.

**Output**

One integer: the smallest sum that cannot be created.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Sort the coins and keep `reach`, meaning every sum from 1 to `reach` is achievable. A coin larger than `reach + 1` leaves a gap.']

SAMPLES = [('5\n2 9 1 2 7\n', '6\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    B = 10**9
    n = 30000
    pw = [1 << i for i in range(30)]
    return [
        '1\n1\n', '1\n2\n', '3\n1 1 1\n', f'1\n{B}\n',
        f'{len(pw)}\n{line(pw)}\n',
        f'{len(pw)}\n{line(pw[:-1] + [pw[-1] + 5])}\n',
        f'12\n{line(ints(rng, 12, 1, 8))}\n',
        f'1000\n{line(ints(rng, 1000, 1, 50))}\n',
        f'50000\n{line(ints(rng, 50000, 1, 3))}\n',
        f'{n}\n{line(ints(rng, n, 1, 10**6))}\n',
    ]
