DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n x n` grid over the first `k` uppercase letters. Count the square subgrids (of any size) that contain every one of the `k` letters at least once.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print the number of square subgrids containing all `k` letters.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
'''

HINTS = ['For each cell and letter, find the smallest square ending at that cell that contains the letter (a Chebyshev distance to the nearest occurrence up-left). The answer per cell is governed by the maximum of these minima over letters.']

SAMPLES = [('5 3\nABBBC\nBBBBC\nBCAAA\nAAAAA\nAAAAA\n', '15\n')]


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
        grid(4, 4, ['ABCD', 'BCDA', 'CDAB', 'DABC']),
        random_grid(10, 3),
        random_grid(50, 4),
        random_grid(200, 26),
    ]
    # One maximum-size test: n = 3000, identical repeating alphabet rows.
    row = ''.join(chr(65 + (j % 26)) for j in range(3000))
    tests.append(grid(3000, 26, [row] * 3000))
    return tests
