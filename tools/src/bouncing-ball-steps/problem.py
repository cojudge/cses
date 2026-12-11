DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A ball starts at the top-left corner `(1, 1)` of an `n × m` grid, moving diagonally away from the corner (down-right). Each step it moves one cell diagonally; whenever it hits a border it reverses the corresponding direction component. After `k` steps, report the ball's cell and how many times it has changed direction in total (each border hit counts once — a corner hit flips both components but counts as one change).

**Input**

- The first line contains `t`, the number of test cases.
- Each of the following `t` lines contains `n`, `m`, and `k`.

**Output**

- For each test case print the row, the column, and the number of direction changes, separated by spaces.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n, m ≤ 10^9
- 0 ≤ k ≤ 10^18
'''

HINTS = ['The row and column move independently with periods 2(n−1) and 2(m−1). A direction change happens exactly when the ball is at a row or column border; a corner step counts once, so subtract the corner steps (CRT over the four border-phase combinations).']

SAMPLES = [('6\n3 4 0\n3 4 1\n3 4 2\n3 4 3\n3 4 4\n42 1337 123456789\n', '1 1 0\n2 2 0\n3 3 1\n2 4 2\n1 3 3\n34 300 3101295\n')]


def gen(rng):
    def make(cases):
        lines = [str(len(cases))]
        for n, m, k in cases:
            lines.append(f"{n} {m} {k}")
        return '\n'.join(lines) + "\n"

    tests = [
        make([(3, 4, 0), (3, 4, 1), (3, 4, 2), (3, 4, 3), (3, 4, 4), (42, 1337, 123456789)]),
        make([(2, 2, 1), (2, 2, 2), (2, 2, 10 ** 18), (10 ** 9, 10 ** 9, 10 ** 18)]),
        make([(rng.randint(2, 10 ** 9), rng.randint(2, 10 ** 9), rng.randint(0, 10 ** 18)) for _ in range(50)]),
    ]
    # One maximum-size test.
    tests.append(make([
        (rng.randint(2, 10 ** 9), rng.randint(2, 10 ** 9), rng.randint(0, 10 ** 18)) for _ in range(1000)
    ]))
    return tests
