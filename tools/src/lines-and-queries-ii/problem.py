DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Process `n` queries of two kinds:

- `1 a b l r`: add the line `y = a·x + b`, which is active only for `l ≤ x ≤ r`;
- `2 x`: print the largest value `a·x + b` among the added lines that are active at `x`, or `NO` if there is none.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains a query `1 a b l r` or `2 x`.

**Output**

For every query of the second kind, print the answer (or `NO`) on its own line.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- −10^9 ≤ a, b ≤ 10^9
- 0 ≤ x ≤ 10^5
- 0 ≤ l ≤ r ≤ 10^5
'''

HINTS = [
    'Use a Li Chao tree over 0..10^5, but insert each line only into the O(log X) nodes that exactly cover [l, r].',
    'A query takes the maximum over the root-to-leaf path; if no node on the path holds a line, the answer is NO.',
]

SAMPLES = [('6\n1 1 2 1 3\n2 3\n2 4\n1 0 4 1 5\n2 3\n2 4\n', '5\nNO\n5\n4\n')]

X = 10**5


def case(rng, n, amax=10**9, xmax=X, padd=0.5, maxlen=X):
    q = []
    for _ in range(n):
        if rng.random() < padd:
            l = rng.randint(0, xmax); r = min(xmax, l + rng.randint(0, maxlen))
            q.append(f'1 {rng.randint(-amax, amax)} {rng.randint(-10**9, 10**9)} {l} {r}')
        else:
            q.append(f'2 {rng.randint(0, xmax)}')
    return f'{n}\n' + '\n'.join(q) + '\n'


def gen(rng):
    return [
        '1\n2 0\n', '2\n1 5 5 3 3\n2 3\n', '3\n1 -1000000000 -1000000000 100000 100000\n2 100000\n2 99999\n',
        case(rng, 30, 10, 20, 0.5, 5), case(rng, 1000, 1000, 500, 0.5, 50),
        case(rng, 800, 10**9, X, 0.3, 100), case(rng, 600, 10**9, X, 0.7, X),
        case(rng, 120000, 10, X, 0.5, X), case(rng, 1000, 100, X, 0.5, 1000),
    ]
