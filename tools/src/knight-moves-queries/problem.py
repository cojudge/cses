DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A knight stands on an infinite chessboard whose rows and columns are numbered from `1`. For each query `(x, y)`, find the minimum number of knight moves needed to reach the top-left corner cell `(1, 1)` from `(x, y)`.

**Input**

- The first line contains `n`, the number of queries.
- Each of the following `n` lines contains `x` and `y`.

**Output**

- For each query print the minimum number of moves.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ x, y ≤ 10^9
'''

HINTS = ['For small coordinates BFS distances on a bounded board (which contains the answer for tiny cases) can be precomputed; for large ones a closed form based on the larger coordinate and color parity works. Watch the exceptional cells next to the corner.']

SAMPLES = [('4\n1 1\n2 3\n4 1\n42 1337\n', '0\n1\n3\n669\n')]


def gen(rng):
    def make(queries):
        lines = [str(len(queries))]
        for x, y in queries:
            lines.append(f"{x} {y}")
        return '\n'.join(lines) + "\n"

    tests = [
        make([(1, 1), (2, 3), (4, 1), (42, 1337)]),
        make([(2, 2), (2, 1), (1, 2), (3, 3), (1, 10 ** 9), (10 ** 9, 10 ** 9)]),
        make([(rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)) for _ in range(100)]),
    ]
    # One large test.
    tests.append(make([
        (rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)) for _ in range(8000)
    ]))
    return tests
