DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a simple polygon (it does not intersect itself) with `n` vertices `(x1, y1), ..., (xn, yn)` in order. A lattice point is a point whose coordinates are integers.

Count the lattice points strictly inside the polygon, and the lattice points on its boundary, and print the two counts.

**Input**

- The first line contains `n`, the number of vertices.
- Each of the next `n` lines contains two integers `x y` for a vertex.

**Output**

Print two integers: the number of lattice points inside the polygon, and the number on its boundary.

**Constraints:**

- 3 ≤ n ≤ 10^5
- -10^9 ≤ xi, yi ≤ 10^9
'''

HINTS = ['Pick\'s theorem: area = I + B/2 - 1, where I and B are the interior and boundary counts.',
         'On each edge, gcd(|dx|, |dy|) lattice steps lie on the boundary; sum them and combine with the doubled area from the shoelace formula.']

SAMPLES = [('4\n1 1\n5 3\n3 5\n1 4\n', '6 8\n')]


def gen(rng):
    def fmt(points):
        return f'{len(points)}\n' + ''.join(f'{x} {y}\n' for x, y in points)

    def transformed_parabola(count, scale):
        while True:
            a, b, c, d = (rng.randint(-3, 3) for _ in range(4))
            if a * d - b * c != 0:
                break
        tx, ty = rng.randint(-1000, 1000), rng.randint(-1000, 1000)
        base = [(i - count // 2, (i - count // 2) ** 2) for i in range(count)]
        return [(scale * (a * x + b * y) + tx, scale * (c * x + d * y) + ty) for x, y in base]

    # A 9999 x 1 rectangle with every boundary lattice point listed as a
    # vertex (20000 vertices in total).
    thin = [(i, 0) for i in range(10000)] + [(9999, 1)] + [(i, 1) for i in range(9998, -1, -1)]

    return [
        fmt([(0, 0), (1, 0), (1, 1), (0, 1)]),
        fmt([(0, 0), (2, 0), (0, 2)]),
        fmt([(0, 0), (6, 0), (6, 6), (3, 3), (0, 6)]),
        fmt([(-1000000000, -1000000000), (1000000000, -1000000000),
             (1000000000, 1000000000), (-1000000000, 1000000000)]),
        fmt(transformed_parabola(63, 1000)),
        fmt(thin),
    ]
