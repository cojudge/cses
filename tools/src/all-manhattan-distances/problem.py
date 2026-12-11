DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given `n` distinct points in the plane. Compute the sum of the Manhattan distances `|x1 − x2| + |y1 − y2|` over all unordered pairs of points.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains two integers `x` and `y`. All points are distinct.

**Output**

The sum of the Manhattan distances over all pairs.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- −10^9 ≤ x, y ≤ 10^9
'''

HINTS = [
    'The x- and y-parts of the distance are independent, so solve the one-dimensional problem twice.',
    'After sorting, the i-th smallest value (0-indexed) is added i times and subtracted n−1−i times. The total can exceed 64-bit integers.',
]

SAMPLES = [('5\n1 1\n3 2\n2 4\n2 1\n4 5\n', '36\n')]


def pts(rng, n, lo, hi):
    seen = set()
    while len(seen) < n:
        seen.add((rng.randint(lo, hi), rng.randint(lo, hi)))
    out = list(seen); rng.shuffle(out)
    return f'{n}\n' + ''.join(f'{x} {y}\n' for x, y in out)


def gen(rng):
    half = 50000
    extreme = [(-10**9, -10**9 + i) for i in range(half)] + [(10**9, 10**9 - i) for i in range(half)]
    return [
        '1\n5 -7\n', '2\n-1000000000 -1000000000\n1000000000 1000000000\n',
        pts(rng, 10, -5, 5), pts(rng, 1000, -10**9, 10**9), pts(rng, 2000, -150, 150),
        f'{2 * half}\n' + ''.join(f'{x} {y}\n' for x, y in extreme),
        pts(rng, 6000, -10**6, 10**6),
    ]


def solve(inp):
    d = list(map(int, inp.split()))
    n = d[0]
    total = 0
    for coords in (sorted(d[1:2 * n + 1:2]), sorted(d[2:2 * n + 1:2])):
        prefix = 0
        for i, v in enumerate(coords):
            total += v * i - prefix
            prefix += v
    return f'{total}\n'
