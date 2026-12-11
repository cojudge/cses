DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given `n` axis-parallel rectangles. Compute the area of their union, i.e. the total area covered by at least one rectangle.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains four integers `x1`, `y1`, `x2`, `y2`: a rectangle with lower-left corner `(x1, y1)` and upper-right corner `(x2, y2)`.

**Output**

The area of the union.

**Constraints:**

- 1 ≤ n ≤ 10^5
- −10^6 ≤ x1 < x2 ≤ 10^6
- −10^6 ≤ y1 < y2 ≤ 10^6
'''

HINTS = [
    'Sweep a vertical line over the x-coordinates of the rectangle sides. Between two consecutive event coordinates, the covered area is (covered length on the sweep line) × (width).',
    'Maintain the covered length with a segment tree over the y-coordinates that stores, for each node, how many rectangles cover it completely and the covered length below it.',
]

SAMPLES = [('3\n1 3 4 5\n3 1 7 4\n5 3 8 6\n', '24\n')]


def rects(rng, n, lo, hi, maxside):
    out = []
    for _ in range(n):
        x1 = rng.randint(lo, hi - 1); y1 = rng.randint(lo, hi - 1)
        x2 = min(hi, x1 + rng.randint(1, maxside)); y2 = min(hi, y1 + rng.randint(1, maxside))
        out.append(f'{x1} {y1} {x2} {y2}')
    return f'{n}\n' + '\n'.join(out) + '\n'


def gen(rng):
    return [
        '1\n-1000000 -1000000 1000000 1000000\n',
        '2\n0 0 2 2\n0 0 2 2\n', '2\n0 0 2 2\n2 0 4 2\n', '3\n0 0 10 10\n2 2 3 3\n4 4 5 5\n',
        rects(rng, 10, -10, 10, 5), rects(rng, 300, -1000, 1000, 400),
        rects(rng, 1200, -10**6, 10**6, 2000), rects(rng, 1500, -100, 100, 50),
        '3000\n' + '\n'.join(f'{-i - 1} {-10**6} {i + 1} {10**6}' if i % 2 else f'{-10**6} {-i - 1} {10**6} {i + 1}'
                              for i in range(3000)) + '\n',
        rects(rng, 30000, -10**5, 10**5, 10**4),
    ]
