DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n x n` grid over the first `k` uppercase letters. For each letter, count the rectangular subgrids (of any positive height and width) whose cells all contain that letter.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print `k` lines: for each letter from the first to the `k`-th, the number of monochromatic rectangular subgrids of that letter.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
'''

HINTS = ['For a fixed bottom row, each column has a height: the number of consecutive equal letters upward. Within a maximal block of one letter in that row, count subrectangles ending at each column from those heights with a monotone stack.']

SAMPLES = [('5 3\nABBBC\nBBBBC\nBCAAA\nAAAAA\nAAAAA\n', '64\n24\n4\n')]


def gen(rng):
    def grid(n, k, rows):
        return f"{n} {k}\n" + "\n".join(rows) + "\n"

    def random_grid(n, k):
        alphabet = ''.join(chr(65 + i) for i in range(k))
        return grid(n, k, [''.join(rng.choices(alphabet, k=n)) for _ in range(n)])

    tests = [
        grid(1, 1, ['A']),
        grid(2, 3, ['AA', 'AB']),
        grid(5, 3, ['AAAAA'] * 5),
        grid(6, 2, [('AB' * 3), ('BA' * 3)] * 3),
        grid(5, 3, ['ABBBC', 'BBBBC', 'BCAAA', 'AAAAA', 'AAAAA']),
        random_grid(10, 3),
        random_grid(50, 4),
        random_grid(200, 26),
    ]
    # One maximum-size test: n = 3000, identical repeating rows.
    row = ''.join(chr(65 + (j % 26)) for j in range(3000))
    tests.append(grid(3000, 26, [row] * 3000))
    return tests
