DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` positive integers, count the contiguous subarrays whose sum is exactly `x`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `a[1], ..., a[n]`.

**Output**

One integer: the number of subarrays with sum `x`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x, a[i] ≤ 10^9
'''

HINTS = ['All values are positive, so a window sum grows when you extend it and shrinks when you drop its left end: use two pointers.']

SAMPLES = [('5 7\n2 4 1 2 7\n', '3\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    B = 10**9
    return [
        '1 5\n5\n', '1 5\n4\n', '4 2\n1 1 1 1\n', '3 6\n1 2 3\n', f'2 {B}\n{B} {B}\n',
        f'10 6\n{line(ints(rng, 10, 1, 4))}\n', f'1000 50\n{line(ints(rng, 1000, 1, 10))}\n',
        f'10000 100000\n{line(ints(rng, 10000, 1, 100))}\n',
        f'{n} 1000000\n{line(ints(rng, n, 1, 1000))}\n',
        f'100000 50000\n{line([1] * 100000)}\n',
    ]
