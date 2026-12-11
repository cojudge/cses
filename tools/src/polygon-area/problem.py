DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given a simple polygon (it does not intersect itself) with vertices `(x1, y1), (x2, y2), ..., (xn, yn)` in order. Consecutive vertices, and also the last and the first, are joined by edges.

Calculate the area of the polygon. Because the area can be a half-integer, print twice the area as an integer: if the area is `a`, print `2a`.

**Input**

- The first line contains `n`, the number of vertices.
- Each of the next `n` lines contains two integers `x y` for a vertex.

**Output**

Print one integer: twice the area of the polygon.

**Constraints:**

- 3 ≤ n ≤ 1000
- -10^9 ≤ xi, yi ≤ 10^9
'''

HINTS = ['The shoelace formula sums x[i] * y[i+1] - x[i+1] * y[i] over all edges; its absolute value is exactly twice the area.',
         'The sum can reach about 10^21, so exact big integers (or 128-bit integers) are needed.']

SAMPLES = [('4\n1 1\n4 2\n3 5\n1 4\n', '16\n')]


def gen(rng):
    def fmt(points):
        return f'{len(points)}\n' + ''.join(f'{x} {y}\n' for x, y in points)

    def transformed_parabola(count, scale):
        # Points on a parabola plus the closing chord form a simple
        # (convex) polygon; an invertible integer map keeps it simple.
        while True:
            a, b, c, d = (rng.randint(-3, 3) for _ in range(4))
            if a * d - b * c != 0:
                break
        tx, ty = rng.randint(-1000, 1000), rng.randint(-1000, 1000)
        base = [(i - count // 2, (i - count // 2) ** 2) for i in range(count)]
        return [(scale * (a * x + b * y) + tx, scale * (c * x + d * y) + ty) for x, y in base]

    return [
        fmt([(0, 0), (4, 0), (0, 3)]),
        fmt([(0, 0), (0, 3), (4, 0)]),  # clockwise order
        fmt([(0, 0), (4, 0), (4, 4), (2, 2), (0, 4)]),  # concave
        fmt([(-1000000000, -1000000000), (1000000000, -1000000000),
             (1000000000, 1000000000), (-1000000000, 1000000000)]),
        fmt(transformed_parabola(63, 1000)),
        fmt([(i, i * i) for i in range(1000)]),
    ]
