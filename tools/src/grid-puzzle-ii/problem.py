DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an `n × n` grid of coin counts, choose cells so that row `i` contains exactly `a[i]` chosen cells and column `j` exactly `b[j]`, maximizing the total number of coins in chosen cells. Print the maximum total and any optimal choice, or `-1` if impossible. (The sums of `a` and `b` are equal.)

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]`.
- Then there are `n` lines with `n` integers `c[i][j]`: the coin counts.

**Output**

- If impossible, print only `-1`.
- Otherwise first print `k`, the maximum total number of coins, then `n` lines with `X` for chosen cells and `.` otherwise. If several optimal choices exist, print any of them.

**Constraints:**

- 1 ≤ n ≤ 50
- 0 ≤ a[i], b[j] ≤ n
- 0 ≤ c[i][j] ≤ 1000
'''

HINTS = ['Model as min-cost flow on the same bipartite network as the unweighted version, with row-to-column edges at cost −c[i][j]. Successive shortest augmenting paths find the optimum.']

SAMPLES = [('5\n0 1 3 2 0\n1 2 2 0 1\n2 5 1 5 1\n0 2 5 1 2\n3 8 9 3 5\n1 4 3 7 3\n0 3 6 2 8\n', '32\n.....\n..X..\n.XX.X\nXX...\n.....\n')]


def gen(rng):
    def make(n, a, b, c):
        lines = [str(n), ' '.join(map(str, a)), ' '.join(map(str, b))]
        for row in c:
            lines.append(' '.join(map(str, row)))
        return '\n'.join(lines) + "\n"

    def from_grid(grid, coins):
        n = len(grid)
        a = [sum(1 for ch in row if ch == 'X') for row in grid]
        b = [sum(1 for i in range(n) if grid[i][j] == 'X') for j in range(n)]
        return make(n, a, b, coins)

    def rand_instance(n, p):
        grid = [['X' if rng.random() < p else '.' for _ in range(n)] for _ in range(n)]
        coins = [[rng.randint(0, 1000) for _ in range(n)] for _ in range(n)]
        return from_grid(grid, coins)

    tests = [
        make(5, [0, 1, 3, 2, 0], [1, 2, 2, 0, 1],
             [[2, 5, 1, 5, 1], [0, 2, 5, 1, 2], [3, 8, 9, 3, 5], [1, 4, 3, 7, 3], [0, 3, 6, 2, 8]]),
        make(2, [2, 0], [1, 1], [[5, 6], [7, 8]]),
        make(3, [2, 2, 2], [3, 2, 1], [[5, 6, 7], [8, 9, 10], [11, 12, 13]]),
        rand_instance(10, 0.4),
        rand_instance(20, 0.5),
    ]
    # One maximum-size test.
    tests.append(rand_instance(50, 0.5))
    return tests
