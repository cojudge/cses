DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n x n` grid over the first `k` uppercase letters. For each letter, count the rectangular subgrids (of any positive height and width) whose border (the cells on the outermost rows and columns of the rectangle) consists entirely of that letter. The interior may contain anything. A rectangle of height `1` or width `1` has its whole cells as its border.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print `k` lines: for each letter from the first to the `k`-th, the number of rectangular subgrids whose border is that letter.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ k ≤ 26
'''

HINTS = ['Fix the top and bottom rows. A column between them is usable on the border only if the whole column segment is one letter; then count left sides between the top/bottom horizontal runs ending at each right side.']

SAMPLES = [('5 3\nABBBC\nABABC\nABBBC\nABBBC\nCCCCC\n', '11\n38\n29\n')]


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
        random_grid(10, 3),
        random_grid(30, 4),
        random_grid(100, 26),
        random_grid(150, 4),
    ]
    # One large test.
    tests.append(random_grid(400, 26))
    return tests
