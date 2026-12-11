DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an `n × n` grid, choose some cells (`X`) so that row `i` contains exactly `a[i]` chosen cells and column `j` contains exactly `b[j]` chosen cells. Print any valid choice, or `-1` if impossible.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]`.

**Output**

- Print `n` lines with `X` for chosen cells and `.` otherwise, or the single integer `-1` if no valid choice exists. If several choices exist, print any of them.

**Constraints:**

- 1 ≤ n ≤ 50
- 0 ≤ a[i], b[j] ≤ n
'''

HINTS = ['Model as a flow network: source to rows with capacity a[i], rows to columns with capacity 1, columns to sink with capacity b[j]. A flow saturating all demand gives the grid.']

SAMPLES = [('5\n0 1 3 2 0\n1 2 2 0 1\n', '.....\n..X..\n.XX.X\nXX...\n.....\n')]


def gen(rng):
    def make(n, a, b):
        return f"{n}\n" + ' '.join(map(str, a)) + "\n" + ' '.join(map(str, b)) + "\n"

    def from_grid(grid):
        n = len(grid)
        a = [sum(1 for ch in row if ch == 'X') for row in grid]
        b = [sum(1 for i in range(n) if grid[i][j] == 'X') for j in range(n)]
        return make(n, a, b)

    def rand_grid(n, p):
        return [''.join('X' if rng.random() < p else '.' for _ in range(n)) for _ in range(n)]

    tests = [
        make(5, [0, 1, 3, 2, 0], [1, 2, 2, 0, 1]),
        make(3, [3, 0, 0], [1, 1, 1]),
        make(3, [2, 2, 2], [3, 3, 0]),
        make(1, [1], [1]),
        make(1, [1], [0]),
        from_grid(rand_grid(10, 0.4)),
        from_grid(rand_grid(30, 0.5)),
    ]
    # One maximum-size test.
    tests.append(from_grid(rand_grid(50, 0.5)))
    return tests
