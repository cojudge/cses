DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A campground is a grid where some squares hold a reserved campsite and others are free. The travel distance between squares `(x1, y1)` and `(x2, y2)` is the Manhattan distance `|x1-x2| + |y1-y2|`. For each free campsite, consider its distance to the nearest reserved campsite. Print the maximum of these distances over all free campsites.

**Input**

- The first line contains `n` and `m`: the numbers of reserved and free campsites.
- The next `n` lines give the reserved campsites as `x y`.
- The next `m` lines give the free campsites as `x y`.
- Every square contains at most one campsite.

**Output**

Print the longest distance from a free campsite to its nearest reserved campsite.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 1 ≤ x, y ≤ 10^6
'''

HINTS = ['Split reserved points by quadrant relative to a query: in each quadrant the Manhattan distance is a linear form. Sweep by x with a segment tree over compressed y for each of the four sign combinations.']

SAMPLES = [('4 2\n1 1\n5 2\n2 6\n4 7\n1 3\n7 5\n', '5\n')]


def gen(rng):
    def make(reserved, free):
        lines = [f"{len(reserved)} {len(free)}"]
        lines += [f"{x} {y}" for x, y in reserved]
        lines += [f"{x} {y}" for x, y in free]
        return "\n".join(lines) + "\n"

    def random_points(n, m):
        points = set()
        while len(points) < n + m:
            points.add((rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 6)))
        points = sorted(points)
        return points[:n], points[n:]

    tests = [
        make([(50, 50)], [(1, 1)]),
        make([(1, 1), (1, 100), (100, 1), (100, 100)], [(50, 50), (1, 50)]),
        make([(1, 1), (5, 2), (2, 6), (4, 7)], [(1, 3), (7, 5)]),
    ]
    res, free = random_points(50, 50)
    tests.append(make(res, free))
    res, free = random_points(1500, 1500)
    tests.append(make(res, free))
    # One large test.
    res, free = random_points(60000, 60000)
    tests.append(make(res, free))
    return tests
