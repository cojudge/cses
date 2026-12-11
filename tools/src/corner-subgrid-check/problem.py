DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an `n` by `n` grid of uppercase letters. The letters are the first `k` uppercase letters. A *subgrid* is determined by two distinct rows and two distinct columns; its four corners are the cells at the intersections.

For each letter separately, determine whether there is a subgrid (of height and width at least 2) whose four corners all contain that letter.

**Input**

- The first line contains `n` and `k`.
- Each of the next `n` lines contains a string of length `n`.

**Output**

Print `k` lines: for each of the first `k` letters, `YES` if a valid subgrid has all four corners equal to that letter, otherwise `NO`.

**Constraints:**

- 1 ≤ n ≤ 3000
- 1 ≤ k ≤ 26
'''

HINTS = ['For a fixed letter, a valid subgrid is exactly a pair of columns that both contain the letter in at least two different rows.',
         'Remember, per column pair, whether a previous row contained both columns (bitsets over columns make this fast); a repeat in a later row is the answer.']

SAMPLES = [('4 5\nAAAA\nCBBC\nCBBE\nAAAA\n', 'YES\nYES\nNO\nNO\nNO\n')]


def gen(rng):
    def fmt(n, k, rows):
        return f'{n} {k}\n' + '\n'.join(rows) + '\n'

    def random_grid(n, letters):
        return [''.join(rng.choices(letters, k=n)) for _ in range(n)]

    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    base = alphabet * 200
    shifted_rows = [base[shift:shift + 3000] for shift in range(26)]
    max_rows = [shifted_rows[i % 26] for i in range(3000)]

    return [
        fmt(1, 1, ['A']),
        fmt(2, 2, ['AA', 'AA']),
        fmt(6, 3, [''.join(alphabet[(i + j) % 3] for j in range(6)) for i in range(6)]),
        fmt(50, 5, random_grid(50, 'ABCDE')),
        fmt(300, 26, random_grid(300, alphabet)),
        fmt(3000, 26, max_rows),
    ]
