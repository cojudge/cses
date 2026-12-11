DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n × m` grid and two different squares `a = (y1, x1)` and `b = (y2, x2)` (row, column). Find a path that starts at `a`, ends at `b`, moves between side-adjacent squares and visits every square of the grid exactly once.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains six integers `n`, `m`, `y1`, `x1`, `y2`, `x2`.

**Output**

For each test print `YES` if such a path exists and `NO` otherwise. After `YES`, print the path on the next line as a string of moves `U` (up), `D` (down), `L` (left) and `R` (right). If there are several paths, print any of them.

**Constraints:**

- 1 ≤ t ≤ 100
- 1 ≤ n, m ≤ 50
- 1 ≤ y1, y2 ≤ n and 1 ≤ x1, x2 ≤ m
- (y1, x1) ≠ (y2, x2)
'''

HINTS = [
    'Colour the grid like a chessboard. The path alternates colours, which already rules out many pairs; besides that, only grids of width 1, 2 or 3 have extra impossible configurations.',
    'Build the path recursively: if a 2-wide strip along a side contains neither endpoint, solve the rest and splice the strip into an edge that runs along it. Otherwise split the grid into two rectangles, one containing each endpoint.',
]

SAMPLES = [('5\n1 3 1 1 1 3\n1 3 1 2 1 3\n2 2 1 1 2 2\n2 2 1 1 2 1\n4 7 1 3 3 6\n',
            'YES\nRR\nNO\nNO\nYES\nRDL\nYES\nRRRRDDDLLLLLLUUURDDRURDRURD\n')]


def pack(cases):
    return f'{len(cases)}\n' + ''.join(' '.join(map(str, c)) + '\n' for c in cases)


def gen(rng):
    def rand_case(n, m):
        while True:
            y1, x1, y2, x2 = rng.randint(1, n), rng.randint(1, m), rng.randint(1, n), rng.randint(1, m)
            if (y1, x1) != (y2, x2):
                return (n, m, y1, x1, y2, x2)

    def rand_case_parity(n, m):   # prefer colour-compatible pairs so that many answers are YES
        for _ in range(50):
            c = rand_case(n, m)
            a, b = (c[2] + c[3]) & 1, (c[4] + c[5]) & 1
            if (n * m) % 2 == 0 and a != b:
                return c
            if (n * m) % 2 == 1 and a == b == 0:
                return c
        return rand_case(n, m)

    tests = []
    small = [(n, m, y1, x1, y2, x2) for n in range(1, 4) for m in range(1, 5)
             for y1 in range(1, n + 1) for x1 in range(1, m + 1)
             for y2 in range(1, n + 1) for x2 in range(1, m + 1) if (y1, x1) != (y2, x2)]
    rng.shuffle(small)
    for i in range(0, min(len(small), 300), 100):
        tests.append(pack(small[i:i + 100]))
    thin = [rand_case_parity(rng.choice([2, 3]), rng.randint(2, 50)) for _ in range(50)]
    thin += [tuple([c[1], c[0], c[3], c[2], c[5], c[4]]) for c in thin]
    tests.append(pack(thin))
    tests.append(pack([rand_case_parity(rng.randint(1, 12), rng.randint(1, 12)) for _ in range(100)]))
    tests.append(pack([rand_case(rng.randint(1, 50), rng.randint(1, 50)) for _ in range(100)]))
    corners = []
    for _ in range(100):
        n, m = rng.randint(40, 50), rng.randint(40, 50)
        c = rand_case_parity(n, m)
        corners.append(c)
    tests.append(pack(corners))
    big = [(50, 50, 1, 1, 50, 49), (50, 50, 1, 2, 2, 2), (49, 49, 1, 1, 49, 49), (49, 49, 25, 25, 1, 1),
           (50, 49, 2, 2, 49, 48), (3, 50, 2, 1, 1, 50), (2, 50, 1, 25, 2, 25), (1, 50, 1, 1, 1, 50)]
    big += [rand_case_parity(50, 50) for _ in range(92)]
    tests.append(pack(big))
    return tests
