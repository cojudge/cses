DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n x n` grid over the first `k` uppercase letters. For each letter, count the square subgrids whose border (the cells on the outermost rows and columns of the square) consists entirely of that letter. The interior of the square may contain anything. A `1 x 1` square's border is its single cell.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print `k` lines: for each letter from the first to the `k`-th, the number of square subgrids whose border is that letter.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
'''

HINTS = ['Precompute, for each cell, how many equal letters extend left and up. A square ending at (i, j) needs both runs at least its side, and then only its top row and left column runs still have to be checked.']

SAMPLES = [('5 3\nABBBC\nABABC\nABBBC\nABBBC\nCCCCC\n', '5\n14\n9\n')]


def gen(rng):
    def grid(n, k, rows):
        return f"{n} {k}\n" + "\n".join(rows) + "\n"

    def random_grid(n, k):
        alphabet = ''.join(chr(65 + i) for i in range(k))
        return grid(n, k, [''.join(rng.choices(alphabet, k=n)) for _ in range(n)])

    tests = [
        grid(1, 1, ['A']),
        grid(1, 26, ['Z']),
        grid(5, 3, ['AAAAA'] * 5),
        grid(5, 3, ['ABBBC', 'ABABC', 'ABBBC', 'ABBBC', 'CCCCC']),
        grid(6, 2, [('AB' * 3), ('BA' * 3)] * 3),
        random_grid(10, 3),
        random_grid(50, 4),
        grid(500, 3, ['A' * 500] * 500),
    ]
    # One maximum-size test: n = 3000 over a 4-letter alphabet, so
    # horizontal/vertical runs (and hence candidate square sizes per
    # cell) stay short.
    tests.append(random_grid(600, 4))
    return tests
