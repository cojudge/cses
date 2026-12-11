DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, find the maximum sum of a contiguous subarray whose length is at least `a` and at most `b`.

**Input**

- The first line contains `n`, `a` and `b`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

One integer: the maximum subarray sum among subarrays with length between `a` and `b` inclusive.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a ≤ b ≤ n
- -10^9 ≤ x[i] ≤ 10^9
'''

HINTS = ['With prefix sums P, you want max over i of P[i] - min(P[j]) for j in [i - b, i - a]. The window of j slides, so a monotonic deque gives the minimum.']

SAMPLES = [('8 1 2\n-1 3 -2 5 3 -5 2 2\n', '8\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    B = 10**9
    return [
        '1 1 1\n-5\n', '3 3 3\n-1 -2 -3\n', '4 2 3\n1 -10 1 -10\n', f'5 1 5\n{B} {B} {B} {B} {B}\n',
        f'10 2 5\n{line(ints(rng, 10, -20, 20))}\n', f'100 10 30\n{line(ints(rng, 100, -50, 50))}\n',
        f'1000 1 1000\n{line(ints(rng, 1000, -1000, 1000))}\n',
        f'10000 100 20000\n{line(ints(rng, 10000, -10**6, 10**6))}\n',
        f'100000 1 100000\n{line(ints(rng, 100000, -10**6, 10**6))}\n',
        f'{n} 1 100\n{line([-B] * n)}\n',
    ]
