DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A set of points is built up one point at a time: `n` points are added in the given order. After each addition, consider all pairs of points currently in the set and compute the largest Manhattan distance between any two of them, where the Manhattan distance of `(x1, y1)` and `(x2, y2)` is `|x1 - x2| + |y1 - y2|`. With a single point in the set, the maximum distance is `0`.

**Input**

- The first line contains `n`, the number of points.
- Each of the next `n` lines contains two integers `x y` for a point. All points are distinct.

**Output**

After each addition, print the current maximum Manhattan distance on its own line.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- -10^9 ≤ x, y ≤ 10^9
'''

HINTS = ['Manhattan distance can be rewritten with the four sign combinations of x and y: |dx| + |dy| is the maximum of |(x+y) differences| and |(x-y) differences| over the achieving pair.',
         'The diameter is therefore max(range of x+y, range of x-y) over the inserted points; keep the running minimum and maximum of both quantities.']

SAMPLES = [('5\n1 1\n3 2\n2 4\n2 1\n4 5\n', '0\n3\n4\n4\n7\n')]


def gen(rng):
    def fmt(points):
        return f'{len(points)}\n' + ''.join(f'{x} {y}\n' for x, y in points)

    def random_points(count, hi):
        points = set()
        while len(points) < count:
            points.add((rng.randint(-hi, hi), rng.randint(-hi, hi)))
        points = list(points)
        rng.shuffle(points)
        return points

    return [
        fmt([(7, -3)]),
        fmt([(0, 0), (10, 0), (0, 10), (10, 10), (-5, 5)]),
        fmt([(0, 0), (3, 1), (1, 3), (-4, -4), (1000000000, -1000000000), (-1000000000, 1000000000)]),
        fmt(random_points(500, 1000000000)),
        fmt(random_points(3000, 1000)),
        fmt(random_points(90000, 1000000)),
    ]
