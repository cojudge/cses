DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a list of `n` integers. For each element `x` of the list, compute three counts over all elements `y` of the list (`y` ranges over all `n` elements, including `x` itself and repeated values):

1. the number of `y` with `x | y = x` (bitwise or),
2. the number of `y` with `x & y = x` (bitwise and),
3. the number of `y` with `x & y ≠ 0`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

`n` lines, one per element in input order, each containing the three counts.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^6
'''

HINTS = [
    'x | y = x means y is a bitwise subset of x; x & y = x means y is a superset of x.',
    'Use sum-over-subsets (and over supersets) on a frequency table of size 2^20. For the third count, subtract the number of y that are subsets of the complement of x.',
]

SAMPLES = [('5\n3 7 2 9 2\n', '3 2 5\n4 1 5\n2 4 4\n1 1 3\n2 4 4\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1\n1\n', '1\n1000000\n', '4\n5 5 5 5\n', '3\n1 2 4\n',
            '20\n' + ' '.join(str(1 << i) for i in range(20)) + '\n',
            arr(rng, 10, 1, 15), arr(rng, 500, 1, 10**6), arr(rng, 3000, 1, 63),
            arr(rng, 200000, 1, 1000000)]
