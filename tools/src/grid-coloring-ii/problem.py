DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an `n × m` grid where each cell contains `A`, `B`, or `C`, recolor every cell with `A`, `B`, or `C` such that the new character differs from the original character in that cell, and no two orthogonally adjacent cells share the same character. Print any valid recoloring, or `IMPOSSIBLE` if none exists.

**Input**

- The first line contains `n` and `m`.
- Then there are `n` lines, each with `m` characters describing the grid.

**Output**

- Print the recolored grid (rows of `m` characters), or the single word `IMPOSSIBLE` if no valid recoloring exists. If several valid recolorings exist, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 500
'''

HINTS = ['With 3 colors, cells at distance 2 in a row or column interact. Dimensions of size 1 need case analysis; grids of size at least 2×2 can be colored constructively except possibly 2×2 all-different corners; at least 3×3 always works.']

SAMPLES = [('3 4\nAAAA\nCCBB\nABCA\n', 'BCBC\nABCA\nCABC\n')]


def gen(rng):
    def make(rows):
        return f"{len(rows)} {len(rows[0])}\n" + '\n'.join(rows) + "\n"

    def rand_grid(n, m):
        return [''.join(rng.choice('ABC') for _ in range(m)) for _ in range(n)]

    tests = [
        make(['A']),
        make(['ABCABCABC']),
        make(['AB', 'BA']),
        make(['AAA', 'AAA', 'AAA']),
        make(['AB', 'CD'.replace('D', 'C'), 'AB']) if False else make(['AB', 'BA', 'AB']),
        make(rand_grid(3, 3)),
        make(rand_grid(10, 10)),
        make(rand_grid(1, 20)),
        make(rand_grid(20, 1)),
    ]
    # One maximum-size test.
    tests.append(make(rand_grid(500, 500)))
    return tests
