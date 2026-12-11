DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A ball starts at the top-left corner `(1, 1)` of an `n × m` grid, moving diagonally away from the corner. It bounces off the borders as usual. Find the smallest positive number of steps after which the ball is back at `(1, 1)` moving in its initial direction, and the number of distinct cells it visits until then (including the starting cell).

**Input**

- The first line contains `t`, the number of test cases.
- Each of the following `t` lines contains `n` and `m`.

**Output**

- For each test case print the number of steps and the number of distinct visited cells.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n, m ≤ 10^9
'''

HINTS = ['Both coordinates return to the start together after lcm(2(n−1), 2(m−1)) steps. Writing A = n−1, B = m−1 and g = gcd(A, B), the visited cells satisfy a congruence along the diagonal in the unfolded grid.']

SAMPLES = [('4\n3 4\n2 2\n19 18\n42 1337\n', '12 6\n2 2\n612 171\n109552 28077\n')]


def gen(rng):
    def make(cases):
        lines = [str(len(cases))]
        for n, m in cases:
            lines.append(f"{n} {m}")
        return '\n'.join(lines) + "\n"

    tests = [
        make([(3, 4), (2, 2), (19, 18), (42, 1337)]),
        make([(2, 10 ** 9), (10 ** 9, 2), (10 ** 9, 10 ** 9), (3, 3)]),
        make([(rng.randint(2, 10 ** 9), rng.randint(2, 10 ** 9)) for _ in range(50)]),
    ]
    # One maximum-size test.
    tests.append(make([
        (rng.randint(2, 10 ** 9), rng.randint(2, 10 ** 9)) for _ in range(1000)
    ]))
    return tests
