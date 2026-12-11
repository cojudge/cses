DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Process `n` queries of two kinds:

- `1 a b`: add the line `y = a·x + b`;
- `2 x`: print the largest value `a·x + b` among all lines added so far.

The first query is always of the first kind.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains a query `1 a b` or `2 x`.

**Output**

For every query of the second kind, print the answer on its own line.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- −10^9 ≤ a, b ≤ 10^9
- 0 ≤ x ≤ 10^5
'''

HINTS = [
    'The query points are integers in a small range, so a Li Chao tree over 0..10^5 works online.',
    'Each node keeps the line that is best at its midpoint; the other line can only win on one side, so it moves into one child.',
]

SAMPLES = [('6\n1 1 2\n2 1\n2 3\n1 0 4\n2 1\n2 3\n', '3\n5\n4\n5\n')]

X = 10**5


def case(rng, n, amax=10**9, bmax=10**9, xmax=X, padd=0.5):
    q = [f'1 {rng.randint(-amax, amax)} {rng.randint(-bmax, bmax)}']
    for _ in range(n - 1):
        if rng.random() < padd:
            q.append(f'1 {rng.randint(-amax, amax)} {rng.randint(-bmax, bmax)}')
        else:
            q.append(f'2 {rng.randint(0, xmax)}')
    return f'{n}\n' + '\n'.join(q) + '\n'


def gen(rng):
    return [
        '2\n1 -1000000000 -1000000000\n2 100000\n',
        '3\n1 1000000000 1000000000\n2 100000\n2 0\n',
        '4\n1 5 5\n1 5 7\n1 5 6\n2 3\n',
        case(rng, 20, 10, 10, 10), case(rng, 1000, 1000, 10**6, 100),
        case(rng, 500, 10**9, 10**9, X, 0.2), case(rng, 1000, 3, 10**9, X, 0.8),
        case(rng, 190000, 3, 1000, X, 0.5),
    ]

