DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given `n` line segments, each of them horizontal or vertical. Count the points where a horizontal segment crosses a vertical one.

It is guaranteed that parallel segments never touch or overlap, and that no endpoint of a segment lies on another segment.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains four integers `x1`, `y1`, `x2`, `y2`: a segment from `(x1, y1)` to `(x2, y2)`. Either `y1 = y2` (horizontal) or `x1 = x2` (vertical).

**Output**

The number of intersection points.

**Constraints:**

- 1 ≤ n ≤ 10^5
- −10^6 ≤ x1 ≤ x2 ≤ 10^6
- −10^6 ≤ y1 ≤ y2 ≤ 10^6
- (x1, y1) ≠ (x2, y2)
'''

HINTS = [
    'Sweep a vertical line from left to right. Keep the y-coordinates of the horizontal segments that the sweep line currently crosses.',
    'At a vertical segment, count the active y-coordinates inside [y1, y2] with a Fenwick tree. The answer can exceed 32 bits.',
]

SAMPLES = [('3\n2 3 7 3\n3 1 3 5\n6 2 6 6\n', '2\n')]

LIM = 10**6


def rand_odd(rng, lo, hi):
    v = rng.randint(lo, hi)
    return v if v % 2 else (v + 1 if v + 1 <= hi else v - 1)


def rand_even(rng, lo, hi):
    v = rng.randint(lo, hi)
    return v if v % 2 == 0 else (v + 1 if v + 1 <= hi else v - 1)


def case(rng, nh, nv, span, lo=-LIM, hi=LIM):
    """Horizontal segments: even y (distinct), odd x endpoints. Vertical: even x (distinct), odd y endpoints.
    Hence no endpoint lies on another segment and parallel segments never meet."""
    segs = []
    ys = set()
    while len(ys) < nh:
        ys.add(rand_even(rng, lo, hi))
    for y in ys:
        a = rand_odd(rng, lo + 1, hi - 1)
        b = min(hi - 1, a + 2 * rng.randint(1, max(1, span // 2)))
        if b % 2 == 0:
            b -= 1
        if b <= a:
            a, b = a - 2, a
        segs.append(f'{a} {y} {b} {y}')
    xs = set()
    while len(xs) < nv:
        xs.add(rand_even(rng, lo, hi))
    for x in xs:
        a = rand_odd(rng, lo + 1, hi - 1)
        b = min(hi - 1, a + 2 * rng.randint(1, max(1, span // 2)))
        if b % 2 == 0:
            b -= 1
        if b <= a:
            a, b = a - 2, a
        segs.append(f'{x} {a} {x} {b}')
    rng.shuffle(segs)
    return f'{len(segs)}\n' + '\n'.join(segs) + '\n'


def gen(rng):
    full = ([f'-999999 {2 * i} 999999 {2 * i}' for i in range(50000)] +
            [f'{2 * i} -999999 {2 * i} 999999' for i in range(50000)])
    rng.shuffle(full)
    return [
        '1\n0 0 5 0\n', '2\n-1 0 1 0\n0 -1 0 1\n', '2\n0 0 5 0\n0 2 4 2\n',
        case(rng, 5, 5, 20, -10, 10), case(rng, 100, 100, 200, -100, 100),
        case(rng, 500, 500, 2000, -3000, 3000), case(rng, 1000, 0, 10**6),
        case(rng, 1200, 1200, 10**5),
        '100000\n' + '\n'.join(full) + '\n',
    ]


def solve(inp):
    d = list(map(int, inp.split()))
    n = d[0]
    events = []   # (x, kind, a, b): kind 0 add y=a, 1 query [a,b], 2 remove y=a
    for i in range(n):
        x1, y1, x2, y2 = d[1 + 4 * i: 5 + 4 * i]
        if y1 == y2:
            events.append((x1, 0, y1, 0)); events.append((x2, 2, y1, 0))
        else:
            events.append((x1, 1, y1, y2))
    events.sort()
    size = 2 * LIM + 2
    tree = [0] * (size + 1)

    def upd(i, v):
        i += LIM + 1
        while i <= size:
            tree[i] += v; i += i & -i

    def pre(i):
        i += LIM + 1; s = 0
        while i > 0:
            s += tree[i]; i -= i & -i
        return s
    total = 0
    for x, kind, a, b in events:
        if kind == 0:
            upd(a, 1)
        elif kind == 2:
            upd(a, -1)
        else:
            total += pre(b) - pre(a - 1)
    return f'{total}\n'
