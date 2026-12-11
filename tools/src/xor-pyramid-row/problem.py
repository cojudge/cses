DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A xor pyramid is built from a bottom row of `n` numbers. Every row above it is one number shorter, and each number in it equals the xor of the two numbers directly below it (its lower-left and lower-right neighbours). The top row contains a single number.

Given the bottom row, print all numbers of the `k`-th row counted from the top (the top row is row 1, so row `k` contains `k` numbers).

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`: the bottom row.

**Output**

The `k` numbers of the `k`-th row from the top, from left to right.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ 10^9
'''

HINTS = [
    'Going up d rows maps a[t] to the xor of a[t+i] over all i with C(d, i) odd.',
    'Going up 2^b rows at once is simple: the new t-th value is a[t] xor a[t + 2^b]. Split the distance n - k into powers of two.',
]

SAMPLES = [('8 5\n2 10 5 12 9 5 1 5\n', '1 10 5 1 8\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1 1\n7\n', '2 2\n4 9\n', '2 1\n4 9\n', '5 3\n5 5 5 5 5\n',
            arr(rng, 9, 1, 20, head='9 4'), arr(rng, 1000, 1, 10**9, head='1000 1'),
            arr(rng, 3000, 1, 1000, head='3000 1234'), arr(rng, 200000, 1, 1000, head='200000 100000'),
            arr(rng, 30000, 1, 1000, head='30000 17')]

