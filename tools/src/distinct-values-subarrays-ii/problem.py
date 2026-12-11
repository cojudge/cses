DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, count the contiguous subarrays that contain at most `k` distinct values.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

One integer: the number of subarrays with at most `k` distinct values.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['For each right end, the valid left ends form a suffix range. Keep a sliding window with counts per value and shrink it while it has more than k distinct values.']

SAMPLES = [('5 2\n1 2 3 1 1\n', '10\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    B = 10**9
    return [
        '1 1\n7\n', '4 1\n5 5 5 5\n', '4 1\n1 2 3 4\n', '4 4\n1 2 3 4\n',
        f'10 3\n{line(ints(rng, 10, 1, 5))}\n', f'100 5\n{line(ints(rng, 100, 1, 12))}\n',
        f'1000 20\n{line(ints(rng, 1000, 1, 100))}\n',
        f'10000 100\n{line(ints(rng, 10000, 1, 10**4))}\n',
        f'80000 1000\n{line(ints(rng, 80000, 1, 3))}\n',
    ]
