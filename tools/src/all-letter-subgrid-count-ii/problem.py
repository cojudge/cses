DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n x n` grid over the first `k` uppercase letters. Count the rectangular subgrids (of any positive height and width) that contain every one of the `k` letters at least once.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print the number of rectangular subgrids containing all `k` letters.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ k ≤ 26
'''

HINTS = ['Fix the top and bottom rows of the strip. Each column then has a bitmask of letters it contains in those rows; sweep the right side maintaining, per letter, its last column containing it — the minimum of those lasts bounds the left side.']

SAMPLES = [('5 3\nABBBC\nBBBBC\nBCAAA\nAAAAA\nAAAAA\n', '70\n')]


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
        grid(5, 3, ['ABBBC', 'BBBBC', 'BCAAA', 'AAAAA', 'AAAAA']),
        random_grid(10, 3),
        random_grid(30, 4),
        random_grid(60, 26),
        random_grid(200, 26),
    ]
    # One maximum-size test: n = 500, every column monochromatic, so
    # a rectangle contains all letters exactly when its columns cover
    # all residues modulo k. (Identical rows keep the test small
    # when compressed.)
    row = ''.join(chr(65 + (j % 26)) for j in range(500))
    tests.append(grid(500, 26, [row] * 500))
    return tests
