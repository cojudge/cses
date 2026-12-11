DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A line passes through points `p1 = (x1, y1)` and `p2 = (x2, y2)`, and there is a third point `p3 = (x3, y3)`. Looking in the direction from `p1` towards `p2`, determine whether `p3` lies to the left of the line, to the right of it, or exactly on the line.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains six integers `x1 y1 x2 y2 x3 y3`.

**Output**

For each test, print `LEFT`, `RIGHT`, or `TOUCH` according to the position of `p3`.

**Constraints:**

- 1 ≤ t ≤ 10^5
- -10^9 ≤ x1, y1, x2, y2, x3, y3 ≤ 10^9
- Point `p1` and `p2` are distinct.
'''

HINTS = ['The sign of the cross product of (p2 - p1) and (p3 - p1) tells the side: positive is left, negative is right, zero is on the line.',
         'Coordinates reach 10^9, so the cross product needs 128-bit (or arbitrary-precision) integer arithmetic, not 32-bit or floating point.']

SAMPLES = [('3\n1 1 5 3 2 3\n1 1 5 3 4 1\n1 1 5 3 3 2\n', 'LEFT\nRIGHT\nTOUCH\n')]


def gen(rng):
    def fmt(cases):
        return f'{len(cases)}\n' + ''.join(' '.join(map(str, c)) + '\n' for c in cases)

    def random_case(hi):
        while True:
            case = tuple(rng.randint(-hi, hi) for _ in range(6))
            if case[0] != case[2] or case[1] != case[3]:
                return case

    extreme = [
        (-1000000000, -1000000000, 1000000000, 1000000000, 1000000000, -1000000000),
        (-1000000000, -1000000000, 1000000000, 1000000000, -1000000000, 1000000000),
        (1000000000, -1000000000, -1000000000, 1000000000, 0, 0),
        (0, 0, 1000000000, 999999999, 999999999, 999999998),
        (-1000000000, 1000000000, 1000000000, -1000000000, 1000000000, 1000000000),
    ]

    basics = [
        (0, 0, 1, 0, 0, 1),
        (0, 0, 1, 0, 0, -1),
        (0, 0, 0, 1, 1, 0),
        (0, 0, 0, 1, -1, 0),
        (0, 0, 2, 2, 5, 5),
        (0, 0, 2, 2, -3, -3),
        (3, 3, 3, 3 + 1, 3, 0),
    ]

    templates = [
        (0, 0, 9, 4, 3, 1),
        (0, 0, 9, 4, 4, -1),
        (-5, -5, 5, 5, 0, 0),
        (1, 2, 3, 4, 5, 6),
        (7, 0, 7, 9, -3, 5),
        (0, 8, 9, 0, 4, 4),
    ]
    max_cases = [templates[rng.randrange(len(templates))] for _ in range(20000)]

    return [
        fmt(basics),
        fmt(extreme),
        fmt([random_case(1000) for _ in range(1000)]),
        fmt([random_case(1000000) for _ in range(2000)]),
        fmt(max_cases),
    ]
