DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers (possibly negative), count the contiguous subarrays whose sum is exactly `x`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `a[1], ..., a[n]`.

**Output**

One integer: the number of subarrays with sum `x`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- -10^9 ≤ x, a[i] ≤ 10^9
'''

HINTS = ['Negative values break the two-pointer idea. Use prefix sums and a hash map counting how often each prefix sum occurred.']

SAMPLES = [('5 7\n2 -1 3 5 -2\n', '2\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    B = 10**9
    return [
        '1 0\n0\n', '1 -5\n-5\n', '4 0\n0 0 0 0\n', '4 0\n1 -1 1 -1\n', f'3 {-B}\n-{B} 0 0\n',
        f'10 3\n{line(ints(rng, 10, -3, 3))}\n', f'1000 0\n{line(ints(rng, 1000, -5, 5))}\n',
        f'10000 7\n{line(ints(rng, 10000, -10, 10))}\n',
        f'100000 0\n{line(ints(rng, 100000, -10**5, 10**5))}\n',
        f'{n} 0\n{line([1, -1] * (n // 2))}\n',
    ]
