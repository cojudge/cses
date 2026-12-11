DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given two line segments in the plane: the first between `(x1, y1)` and `(x2, y2)`, the second between `(x3, y3)` and `(x4, y4)`. Determine whether the segments have at least one point in common. Touching at endpoints, touching in the middle of a segment, and overlapping collinear segments all count as intersecting.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains eight integers `x1 y1 x2 y2 x3 y3 x4 y4`.

**Output**

For each test, print `YES` if the segments intersect, otherwise print `NO`.

**Constraints:**

- 1 ≤ t ≤ 10^5
- -10^9 ≤ x1, y1, x2, y2, x3, y3, x4, y4 ≤ 10^9
- The two endpoints of each segment are distinct.
'''

HINTS = ['Orientation signs from cross products decide the general case: each segment\'s endpoints must lie on opposite sides of the other segment\'s line.',
         'Collinear cases (an endpoint exactly on the other line) need a separate within-the-endpoints-range check.']

SAMPLES = [('5\n1 1 5 3 1 2 4 3\n1 1 5 3 1 1 4 3\n1 1 5 3 2 3 4 1\n1 1 5 3 2 4 4 1\n1 1 5 3 3 2 7 4\n', 'NO\nYES\nYES\nYES\nYES\n')]


def gen(rng):
    def fmt(cases):
        return f'{len(cases)}\n' + ''.join(' '.join(map(str, c)) + '\n' for c in cases)

    def random_case(hi):
        while True:
            pts = [tuple(rng.randint(-hi, hi) for _ in range(2)) for _ in range(4)]
            if pts[0] != pts[1] and pts[2] != pts[3]:
                return pts[0] + pts[1] + pts[2] + pts[3]

    basics = [
        (0, 0, 4, 4, 0, 4, 4, 0),    # proper crossing
        (0, 0, 4, 4, 0, 5, 4, 5),    # parallel, disjoint
        (0, 0, 4, 0, 2, 0, 6, 0),    # collinear overlap
        (0, 0, 2, 0, 3, 0, 5, 0),    # collinear, disjoint
        (0, 0, 4, 4, 2, 2, 6, 0),    # endpoint on segment interior
        (0, 0, 2, 0, 2, 0, 2, 3),    # shared endpoint
        (0, 0, 2, 0, 2, 0, 4, 0),    # collinear, meet at a point
        (0, 0, 4, 0, 5, -1, 5, 1),   # near miss
    ]
    extreme = [
        (-1000000000, -1000000000, 1000000000, 1000000000, -1000000000, 1000000000, 1000000000, -1000000000),
        (-1000000000, 0, 1000000000, 1, 0, -1000000000, 0, 1000000000),
        (0, 0, 1000000000, 1000000000, 0, 1000000000, 1000000000, 0),
    ]
    templates = [
        (0, 0, 9, 9, 0, 9, 9, 0),
        (0, 0, 9, 0, 0, 2, 9, 2),
        (0, 0, 9, 0, 5, 0, 4, 0),
        (1, 1, 2, 2, 5, 5, 9, 9),
        (0, 5, 9, 5, 5, 0, 5, 9),
    ]
    max_cases = [templates[rng.randrange(len(templates))] for _ in range(20000)]

    return [
        fmt(basics),
        fmt(extreme),
        fmt([random_case(1000) for _ in range(1000)]),
        fmt([random_case(1000000) for _ in range(2000)]),
        fmt(max_cases),
    ]
