DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an `n × m` forest map where `.` is empty and `*` has a tree, for every size `a × b` count the number of placements of an `a × b` rectangular building containing no trees.

**Input**

- The first line contains `n` and `m`.
- Then there are `n` lines with `m` characters each.

**Output**

- Print `n` lines, each with `m` integers: the counts for all sizes. Entry `(a, b)` (1-based) is the number of placements of an `a × b` building.

**Constraints:**

- 1 ≤ n, m ≤ 1000
'''

HINTS = ['Process rows as histogram bottoms. For each column as the designated minimum-height bar, intervals where it is the minimum contribute trapezoid-shaped width counts for all heights up to its height; aggregate with difference arrays.']

SAMPLES = [('4 7\n...*.*.\n.*.....\n.......\n......*\n', '24 17 13 9 6 3 1\n16 9 7 5 3 1 0\n9 3 2 1 0 0 0\n3 0 0 0 0 0 0\n')]


def gen(rng):
    def make(rows):
        return f"{len(rows)} {len(rows[0])}\n" + '\n'.join(rows) + "\n"

    def rand_grid(n, m, p):
        return [''.join('*' if rng.random() < p else '.' for _ in range(m)) for _ in range(n)]

    tests = [
        make(['...*.*.', '.*.....', '.......', '......*']),
        make(['.']),
        make(['*']),
        make(['...', '...', '...']),
        make(rand_grid(20, 20, 0.3)),
        make(rand_grid(100, 100, 0.2)),
    ]
    # One maximum-size test.
    tests.append(make(rand_grid(1000, 1000, 0.1)))
    return tests
