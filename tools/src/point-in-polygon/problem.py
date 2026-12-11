DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a simple polygon (it does not intersect itself) with `n` vertices `(x1, y1), ..., (xn, yn)` in order, and `m` query points. For each query point, determine whether it lies strictly inside the polygon, strictly outside it, or exactly on its boundary (on an edge or a vertex).

**Input**

- The first line contains `n` and `m`: the number of vertices and query points.
- Each of the next `n` lines contains two integers `x y` for a polygon vertex.
- Each of the next `m` lines contains two integers `x y` for a query point.

**Output**

For each query point, print `INSIDE`, `OUTSIDE`, or `BOUNDARY`.

**Constraints:**

- 3 ≤ n ≤ 1000
- 1 ≤ m ≤ 1000
- -10^9 ≤ xi, yi ≤ 10^9
- -10^9 ≤ x, y ≤ 10^9 for the query points
'''

HINTS = ['First check whether the point lies on any edge segment (collinear cross product zero and within the coordinate ranges): that is the boundary case.',
         'Otherwise cast a ray and count edge crossings with exact integer comparisons, using a half-open rule for vertices so they are not double-counted.']

SAMPLES = [('4 3\n1 1\n4 2\n3 5\n1 4\n2 3\n3 1\n1 3\n', 'INSIDE\nOUTSIDE\nBOUNDARY\n')]


def gen(rng):
    def fmt(poly, queries):
        return (f'{len(poly)} {len(queries)}\n'
                + ''.join(f'{x} {y}\n' for x, y in poly)
                + ''.join(f'{x} {y}\n' for x, y in queries))

    def random_queries(count, lo, hi):
        return [(rng.randint(lo, hi), rng.randint(lo, hi)) for _ in range(count)]

    # Points on a parabola plus the closing chord are in convex position.
    parabola = [(i, i * i) for i in range(-15, 16)]
    big_parabola = [(i - 500, (i - 500) ** 2) for i in range(1000)]

    return [
        fmt([(0, 0), (4, 0), (0, 3)],
            [(1, 1), (2, 1), (2, 2), (0, 0), (4, 0), (5, 5)]),
        fmt([(0, 0), (6, 0), (6, 6), (3, 3), (0, 6)],
            [(3, 5), (3, 2), (4, 4), (3, 3), (0, 3), (7, 3), (3, 6)]),
        fmt([(0, 0), (10, 0), (10, 10), (0, 10)],
            [(5, 5), (0, 5), (5, 0), (10, 10), (11, 5), (-1, -1)]),
        fmt([(-1000000000, -1000000000), (1000000000, -1000000000), (1000000000, 1000000000)],
            [(0, 0), (0, -1), (1, 0), (1000000000, 0), (-1000000000, -1000000000), (-1000000000, 0)]),
        fmt(parabola, random_queries(1000, -20, 230)),
        fmt(big_parabola, random_queries(1000, -600, 260000)),
    ]
