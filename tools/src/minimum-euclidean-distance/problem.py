DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given `n` distinct points in the plane. Find the smallest Euclidean distance `d` between two of them.

To keep the answer an integer, print `d²`, the squared distance `(x1 − x2)² + (y1 − y2)²`.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains two integers `x` and `y`. All points are distinct.

**Output**

The smallest squared distance between two points.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
- −10^9 ≤ x, y ≤ 10^9
'''

HINTS = [
    'Sweep the points by x. Keep the points whose x is within the current best distance d of the sweep line in a set ordered by y.',
    'For each new point only points with y in [y − d, y + d] can improve the answer, and there are O(1) of them in the window. Use squared distances and 64-bit integers.',
]

SAMPLES = [('4\n2 1\n4 4\n1 2\n6 3\n', '2\n')]


def pts(rng, n, lo, hi, transform=None):
    seen = set()
    out = []
    while len(out) < n:
        p = (rng.randint(lo, hi), rng.randint(lo, hi))
        if transform:
            p = transform(p)
        if p not in seen:
            seen.add(p)
            out.append(p)
    return f'{n}\n' + ''.join(f'{x} {y}\n' for x, y in out)


def gen(rng):
    return [
        '2\n-1000000000 -1000000000\n1000000000 1000000000\n',
        '2\n0 0\n0 1\n',
        '3\n1000000000 -1000000000\n-1000000000 1000000000\n1000000000 1000000000\n',
        pts(rng, 10, -5, 5), pts(rng, 300, -10**9, 10**9),
        pts(rng, 1000, 0, 0, lambda p: (7, rng.randint(-10**9, 10**9))),     # all on one vertical line
        pts(rng, 1000, 0, 0, lambda p: (rng.randint(-10**9, 10**9), -3)),    # all on one horizontal line
        pts(rng, 1500, -300, 300),
        pts(rng, 1200, -10**9, 10**9, lambda p: (p[0] // 1000 * 1000, p[1])),
        pts(rng, 50000, -10**6, 10**6),
    ]
