DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an `n × n` grid filled with uppercase letters. Starting in the upper-left square, you walk to the lower-right square moving only **right** or **down**, and write down the letter of every square you visit (including the first and last). Each path produces a string of length `2n - 1`.

Find the lexicographically smallest string that a path can produce.

**Input**

- The first line contains `n`.
- The next `n` lines each contain `n` uppercase letters `A`-`Z`: the grid.

**Output**

The lexicographically smallest path string.

**Constraints:**

- 1 ≤ n ≤ 3000
'''

HINTS = ['All squares on one anti-diagonal are the same number of steps from the start. Keep the set of squares that can still lead to the best prefix, and extend it one diagonal at a time.']

SAMPLES = [('4\nAACA\nBABC\nABDA\nAACA\n', 'AAABACA\n')]


def gen(rng):
    def grid(n, k):
        return f'{n}\n' + '\n'.join(''.join(chr(65 + rng.randrange(k)) for _ in range(n)) for _ in range(n)) + '\n'

    def uniform(n, ch):
        return f'{n}\n' + '\n'.join(ch * n for _ in range(n)) + '\n'
    tests = ['1\nZ\n', '2\nAB\nCD\n', '2\nBA\nAB\n', grid(5, 2), grid(8, 3), grid(30, 2), grid(100, 26),
             uniform(500, 'A'), grid(500, 2)]
    # trap for greedy: a cheap-looking cell that leads to a dead (expensive) region
    n = 3000
    rows = []
    for i in range(n):
        rows.append(''.join('A' if (i + j) % 7 else ('B' if rng.random() < 0.5 else 'A') for j in range(n)))
    tests.append(f'{n}\n' + '\n'.join(rows) + '\n')
    return tests
