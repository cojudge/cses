DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A `2 x n` grid contains some coins in its cells, `2n` coins in total. Move coins one step at a time to an orthogonally adjacent cell so that every cell ends with exactly one coin. Coins are indistinguishable. What is the minimum total number of moves?

**Input**

- The first line contains `n`.
- The next two lines each contain `n` integers: the coin counts in the top and bottom rows.

**Output**

Print the minimum number of moves.

**Constraints:**

- 1 ≤ n ≤ 10^5
- the total number of coins is `2n` (individual cell counts are nonnegative integers)
'''

HINTS = ['Let a column-prefix surplus be fixed, so only the split of the horizontal flow between the two rows at each cut is free. DP over that split is convex piecewise-linear: use the slope trick with a clamp (inf-convolution) step per column.']

SAMPLES = [('4\n0 1 0 1\n2 0 1 3\n', '5\n')]


def gen(rng):
    def make(n, top, bottom):
        return f"{n}\n" + ' '.join(map(str, top)) + "\n" + ' '.join(map(str, bottom)) + "\n"

    def distribution(n):
        cells = [0] * (2 * n)
        for _ in range(2 * n):
            cells[rng.randrange(2 * n)] += 1
        return cells[:n], cells[n:]

    tests = [
        make(1, [2], [0]),
        make(1, [0], [2]),
        make(1, [1], [1]),
        make(4, [0, 1, 0, 1], [2, 0, 1, 3]),
        make(4, [8, 0, 0, 0], [0, 0, 0, 0]),
        make(5, [1] * 5, [1] * 5),
    ]
    top, bottom = distribution(1000)
    tests.append(make(1000, top, bottom))
    # One maximum-size test.
    top, bottom = distribution(100000)
    tests.append(make(100000, top, bottom))
    return tests
