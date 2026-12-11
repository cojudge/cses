DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` line segments with integer endpoints and integer slopes. Segment `i` connects `(x1, y1)` and `(x2, y2)` with `x1 < x2`, and `y2 − y1` is divisible by `x2 − x1`. A segment covers every x with `x1 ≤ x ≤ x2`.

For every `x = 0, 1, ..., m`, find the largest y-value of a segment at that x, or `−1` if no segment covers x.

**Input**

- The first line contains `n` and `m`.
- Each of the next `n` lines contains four integers `x1`, `y1`, `x2`, `y2`.

**Output**

`m + 1` integers: the answers for `x = 0, 1, ..., m`.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 0 ≤ x1 < x2 ≤ m
- 0 ≤ y1, y2 ≤ 10^9
'''

HINTS = [
    'A Li Chao tree answers "maximum of lines at point x". To restrict a line to [x1, x2], insert it into the O(log m) tree nodes that cover that range.',
    'Querying x then takes the maximum over the nodes on the path from the root to leaf x.',
]

SAMPLES = [('4 5\n1 1 3 3\n1 2 4 2\n2 4 5 7\n2 8 5 2\n', '-1 2 8 6 6 7\n')]


def seg(rng, m, maxlen):
    x1 = rng.randint(0, m - 1)
    x2 = min(m, x1 + rng.randint(1, maxlen))
    L = x2 - x1
    lim = 10**9 // L
    s = rng.randint(-lim, lim)
    lo, hi = max(0, -s * L), min(10**9, 10**9 - s * L)
    y1 = rng.randint(lo, hi)
    return f'{x1} {y1} {x2} {y1 + s * L}'


def case(rng, n, m, maxlen):
    return f'{n} {m}\n' + '\n'.join(seg(rng, m, maxlen) for _ in range(n)) + '\n'


def gen(rng):
    return [
        '1 1\n0 0 1 1000000000\n', '1 5\n2 7 3 7\n', '2 4\n0 5 1 5\n3 9 4 0\n',
        case(rng, 10, 10, 4), case(rng, 200, 1000, 30), case(rng, 300, 100, 100),
        case(rng, 600, 800, 50),
        '100000 60000\n' + '\n'.join(f'0 {y} 60000 {y + 60000 * s}' for y, s in [(rng.randint(0, 100), rng.randint(0, 3)) for _ in range(100000)]) + '\n',
        case(rng, 600, 800, 300), case(rng, 1200, 1200, 1200),
    ]
