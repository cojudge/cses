DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, find the largest possible sum of a non-empty contiguous subarray.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

One integer: the maximum subarray sum.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- -10^9 ≤ x[i] ≤ 10^9
'''

HINTS = ['Track the best sum of a subarray ending at the current position: either extend the previous one or start fresh. The subarray must be non-empty, so an all-negative array has a negative answer.']

SAMPLES = [('8\n-1 3 -2 5 3 -5 2 2\n', '9\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    B = 10**9
    n = 30000
    return [
        '1\n-5\n', '1\n7\n', '3\n-3 -1 -2\n', '4\n0 0 0 0\n',
        f'5\n{B} {B} {B} {B} {B}\n', f'3\n-{B} -{B} -{B}\n',
        f'{n}\n{line([B] * n)}\n',
        f'10\n{line(ints(rng, 10, -20, 20))}\n',
        f'1000\n{line(ints(rng, 1000, -1000, 1000))}\n',
        f'120000\n{line(ints(rng, 120000, -10**6, 10**6))}\n',
    ]
