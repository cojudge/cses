DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` line segments. Every segment starts at x-coordinate `0` and ends at x-coordinate `m`: segment `i` connects `(0, y1)` and `(m, y2)`. All endpoints have integer coordinates and every segment has an integer slope, i.e. `y2 − y1` is divisible by `m`.

For every `x = 0, 1, ..., m`, find the largest y-value that any segment reaches at that x.

**Input**

- The first line contains `n` and `m`.
- Each of the next `n` lines contains two integers `y1` and `y2`.

**Output**

`m + 1` integers: the maxima for `x = 0, 1, ..., m`.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 0 ≤ y1, y2 ≤ 10^9
'''

HINTS = [
    'Every segment spans the whole range, so this is the upper envelope of n lines y = y1 + s·x evaluated at m + 1 integer points.',
    'Sort the lines by slope and build the upper hull (convex hull trick), or insert them into a Li Chao tree.',
]

SAMPLES = [('4 5\n1 6\n7 2\n5 5\n10 0\n', '10 8 6 5 5 6\n')]


def case(rng, n, m, smax=None):
    lines = []
    for _ in range(n):
        lim = 10**9 // m
        s = rng.randint(-lim, lim) if smax is None else rng.randint(-smax, smax)
        lo, hi = max(0, -s * m), min(10**9, 10**9 - s * m)
        y1 = rng.randint(lo, hi)
        lines.append(f'{y1} {y1 + s * m}')
    return f'{n} {m}\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return [
        '1 1\n0 1000000000\n', '2 1\n5 5\n5 5\n', '3 4\n0 0\n1000000000 1000000000\n4 0\n',
        case(rng, 10, 10), case(rng, 100, 1), case(rng, 1000, 1000, 3), case(rng, 1200, 500, 10),
        case(rng, 500, 7), case(rng, 60000, 60000, 10),
    ]


def solve(inp):
    d = list(map(int, inp.split()))
    n, m = d[0], d[1]
    # Li Chao-free reference: brute force when small, else the same hull idea via sorting
    lines = sorted({((d[3 + 2 * i] - d[2 + 2 * i]) // m, d[2 + 2 * i]) for i in range(n)})
    best = {}
    for s, b in lines:
        best[s] = max(best.get(s, b), b)
    items = sorted(best.items())
    if len(items) * (m + 1) <= 3 * 10**6:
        return ' '.join(str(max(b + s * x for s, b in items)) for x in range(m + 1)) + '\n'
    hull = []
    for s, b in items:
        while len(hull) >= 2:
            (s1, b1), (s2, b2) = hull[-2], hull[-1]
            if (b1 - b) * (s2 - s1) <= (b1 - b2) * (s - s1):
                hull.pop()
            else:
                break
        hull.append((s, b))
    out, j = [], 0
    for x in range(m + 1):
        while j + 1 < len(hull) and hull[j + 1][0] * x + hull[j + 1][1] >= hull[j][0] * x + hull[j][1]:
            j += 1
        out.append(hull[j][0] * x + hull[j][1])
    return ' '.join(map(str, out)) + '\n'
