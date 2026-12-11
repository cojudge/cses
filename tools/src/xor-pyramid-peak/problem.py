DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A xor pyramid is built from a bottom row of `n` numbers. Every row above it is one number shorter, and each number in it equals the xor of the two numbers directly below it (its lower-left and lower-right neighbours). The top row contains a single number.

Given the bottom row, find the number at the top of the pyramid.

**Input**

- The first line contains `n`, the length of the bottom row.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`.

**Output**

The number at the top of the pyramid.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ 10^9
'''

HINTS = [
    'The top equals the xor of the a[i] whose binomial coefficient C(n-1, i-1) is odd.',
    "By Lucas's theorem, C(m, k) is odd exactly when k & m == k.",
]

SAMPLES = [('8\n2 10 5 12 9 5 1 5\n', '9\n')]


def arr(rng, n, hi=10**9):
    return f'{n}\n' + ' '.join(str(rng.randint(1, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1\n7\n', '2\n1000000000 1\n', '3\n5 5 5\n',
            arr(rng, 5, 20), arr(rng, 16), arr(rng, 17), arr(rng, 1000),
            arr(rng, 200000, 1000)]


def solve(inp):
    d = list(map(int, inp.split()))
    n, row = d[0], d[1:d[0] + 1]
    if n <= 3000:  # direct simulation of the pyramid
        while len(row) > 1:
            row = [row[i] ^ row[i + 1] for i in range(len(row) - 1)]
        return f'{row[0]}\n'
    m, r = n - 1, 0
    for k in range(n):
        if k & m == k:
            r ^= row[k]
    return f'{r}\n'
