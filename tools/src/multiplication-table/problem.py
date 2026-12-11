DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Consider the `n x n` multiplication table whose entry in row `i` and column `j` is `i * j`. Its `n^2` entries are sorted in increasing order (with repetitions). For odd `n`, print the middle entry of this sorted list (the entry at position `(n^2 + 1) / 2` in 1-based order).

**Input**

- The only input line contains `n` (odd).

**Output**

Print the middle entry of the sorted multiplication table.

**Constraints:**

- 1 ≤ n < 10^6
- `n` is odd
'''

HINTS = ['Binary search the answer value x: count entries at most x as a sum over rows of min(n, x / i). The middle entry is the smallest x whose count reaches (n^2+1)/2.']

SAMPLES = [('3\n', '3\n')]


def gen(rng):
    tests = [f'{n}\n' for n in (1, 3, 5, 7, 9, 11)]
    for _ in range(3):
        tests.append(f'{rng.randrange(1, 1000000, 2)}\n')
    # One maximum-size test (the largest odd n below 10^6).
    tests.append('999999\n')
    return tests
