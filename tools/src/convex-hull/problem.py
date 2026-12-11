DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
Given a set of `n` distinct points in the plane, determine the points that lie on the convex hull of the set: the boundary of the smallest convex polygon containing all the points. This includes points that lie collinearly along a hull edge, between its corner endpoints, not only the corners themselves.

**Input**

- The first line contains `n`, the number of points.
- Each of the next `n` lines contains two integers `x y` for a point.

You may assume that all points are distinct and that the convex hull has positive area (the points are not all collinear).

**Output**

First print `k`, the number of points on the convex hull. Then print `k` lines, each with two integers `x y` giving one hull point. The points may be printed in any order.

**Constraints:**

- 3 ≤ n ≤ 2·10^5
- -10^9 ≤ x, y ≤ 10^9
'''

HINTS = ['Sort the points and build lower and upper chains (monotone chain), discarding only strict right turns so collinear points on hull edges are kept.',
         'Cross products need exact integer arithmetic (products reach about 4 * 10^18).']

SAMPLES = [('6\n2 1\n2 5\n3 3\n4 3\n4 4\n6 3\n', '4\n2 1\n2 5\n4 4\n6 3\n')]


def gen(rng):
    def fmt(points):
        return f'{len(points)}\n' + ''.join(f'{x} {y}\n' for x, y in points)

    grid3 = [(x, y) for x in range(3) for y in range(3)]
    square_with_midpoints = [(0, 0), (2, 0), (4, 0), (4, 2), (4, 4),
                             (2, 4), (0, 4), (0, 2), (2, 2)]
    parabola = [(i, i * i) for i in range(-15, 16)] + [(0, 100)]
    triangle = [(0, 0), (10, 0), (0, 10), (5, 5), (2, 2), (1, 1), (3, 3)]

    random_points = set()
    while len(random_points) < 1000:
        random_points.add((rng.randint(0, 50), rng.randint(0, 50)))
    random_points = sorted(random_points)

    big_grid = [(x, y) for x in range(150) for y in range(150)]

    return [
        fmt(triangle),
        fmt(square_with_midpoints),
        fmt(grid3),
        fmt(parabola),
        fmt(random_points),
        fmt(big_grid),
    ]
