DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` positive integers. Split it into exactly `k` non-empty contiguous subarrays so that the largest subarray sum is as small as possible.

Print that minimum possible value of the largest subarray sum.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

One integer: the smallest achievable maximum subarray sum.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k ≤ n
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Binary search the answer S. For a fixed S, greedily extend each part while its sum stays at most S and count the parts needed.']

SAMPLES = [('5 3\n2 4 7 3 5\n', '8\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    B = 10**9
    return [
        '1 1\n5\n', '3 3\n1 2 3\n', '3 1\n1 2 3\n', f'4 2\n{B} {B} {B} {B}\n', '5 2\n1 1 1 1 10\n',
        f'10 3\n{line(ints(rng, 10, 1, 10))}\n', f'100 7\n{line(ints(rng, 100, 1, 100))}\n',
        f'1000 100\n{line(ints(rng, 1000, 1, B))}\n', f'10000 777\n{line(ints(rng, 10000, 1, 10**6))}\n',
        f'{n} 1\n{line([B] * n)}\n', f'{n} {n}\n{line(ints(rng, n, 1, 10**6))}\n',
    ]
