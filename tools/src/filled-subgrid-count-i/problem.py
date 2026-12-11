DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n x n` grid over the first `k` uppercase letters. For each letter, count the square subgrids (of any size) whose cells all contain that letter.

**Input**

- The first line contains `n` and `k`.
- The next `n` lines each contain a string of length `n` over the first `k` uppercase letters.

**Output**

Print `k` lines: for each letter from the first to the `k`-th, the number of monochromatic square subgrids of that letter.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
'''

HINTS = ['Let dp[i][j] be the side of the largest monochromatic square ending at (i, j). If the cells above, left and diagonally above-left share the letter, dp grows by one plus the minimum of the three neighbours.']

SAMPLES = [('5 3\nABBBC\nBBBBC\nBCAAA\nAAAAA\nAAAAA\n', '21\n10\n3\n')]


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
    ]
    # One maximum-size test: n = 3000 with a repeating alphabet row
    # (identical rows keep the stored test small when compressed).
    row = ''.join(chr(65 + (j % 26)) for j in range(3000))
    tests.append(grid(3000, 26, [row] * 3000))
    return tests
