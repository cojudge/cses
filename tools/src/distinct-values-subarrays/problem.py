DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, count how many of its contiguous subarrays consist of pairwise distinct values. Subarrays are counted by their positions, so equal subarrays at different places count separately.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

One integer: the number of subarrays whose elements are all distinct.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['For each right end, find the smallest left end such that the window has distinct values; it never moves left. Add the window length to the answer.']

SAMPLES = [('4\n1 2 1 3\n', '8\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    return [
        '1\n9\n', '5\n4 4 4 4 4\n', '5\n1 2 3 4 5\n',
        f'10\n{line(ints(rng, 10, 1, 4))}\n', f'100\n{line(ints(rng, 100, 1, 20))}\n',
        f'1000\n{line(ints(rng, 1000, 1, 300))}\n',
        f'5000\n{line(ints(rng, 5000, 1, 10**9))}\n',
        f'150000\n{line(ints(rng, 150000, 1, 10**9))}\n',
        f'{n}\n{line([i % 5000 + 1 for i in range(n)])}\n',
    ]
