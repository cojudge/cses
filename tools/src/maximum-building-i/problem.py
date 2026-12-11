DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n x m` forest map where `.` is an empty square and `*` is a tree. Place a rectangular building on empty squares only (no trees inside it), aligned with the grid. What is the maximum possible area of such a building?

**Input**

- The first line contains `n` and `m`.
- The next `n` lines each contain a string of length `m` over `.` and `*`.

**Output**

Print the maximum area of an all-empty rectangle.

**Constraints:**

- 1 ≤ n, m ≤ 1000
'''

HINTS = ['For each row as the bottom of the building, heights are consecutive empty squares upward in each column. The problem becomes the largest rectangle in a histogram for every row.']

SAMPLES = [('4 7\n...*.*.\n.*.....\n.......\n......*\n', '12\n')]


def gen(rng):
    def make(rows):
        n = len(rows)
        m = len(rows[0]) if rows else 0
        return f"{n} {m}\n" + "\n".join(rows) + "\n"

    def random_forest(n, m, tree_prob):
        rows = []
        for _ in range(n):
            rows.append(''.join('*' if rng.random() < tree_prob else '.' for _ in range(m)))
        return make(rows)

    tests = [
        make(['.']),
        make(['*']),
        make(['.....'] * 5),
        make(['***'] * 3),
        make(['.*.', '...', '.*.']),
        make(['...*.*.', '.*.....', '.......', '......*']),
        random_forest(100, 100, 0.3),
        random_forest(200, 300, 0.2),
    ]
    # One maximum-size test: a completely empty 1000 x 1000 forest.
    tests.append(make(['.' * 1000] * 1000))
    return tests
