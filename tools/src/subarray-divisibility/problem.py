DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, count the non-empty contiguous subarrays whose sum is divisible by `n`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.

**Output**

One integer: the number of subarrays whose sum is divisible by `n`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- -10^9 ≤ a[i] ≤ 10^9
'''

HINTS = ['Two prefix sums with the same remainder modulo n bound a subarray whose sum is divisible by n. Be careful with negative remainders.']

SAMPLES = [('5\n3 1 2 7 4\n', '1\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    B = 10**9
    return [
        '1\n5\n', '1\n-7\n', '3\n0 0 0\n', '4\n-1 -1 -1 -1\n', '5\n-3 1 -2 -7 -4\n',
        f'8\n{line(ints(rng, 8, -20, 20))}\n', f'100\n{line(ints(rng, 100, -1000, 1000))}\n',
        f'1000\n{line(ints(rng, 1000, -B, B))}\n', f'10000\n{line(ints(rng, 10000, -10**6, 10**6))}\n',
        f'80000\n{line(ints(rng, 80000, -10**6, 10**6))}\n', f'{n}\n{line([0] * n)}\n', f'{n}\n{line([-B] * n)}\n',
    ]
