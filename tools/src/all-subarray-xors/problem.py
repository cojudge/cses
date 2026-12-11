DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers. Find every value that occurs as the xor sum of at least one non-empty contiguous subarray.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

First print `k`, the number of distinct values that are the xor sum of some subarray. Then print those `k` values in increasing order.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ x[i] ≤ 10^6
'''

HINTS = [
    'A subarray xor is p[r] xor p[l-1] for two prefix xors; every prefix is below 2^20.',
    'Count how often each prefix value occurs and compute the xor convolution of that count vector with itself using the Walsh-Hadamard transform. Treat the value 0 separately.',
]

SAMPLES = [('4\n5 1 5 9\n', '7\n1 4 5 8 9 12 13\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1\n0\n', '1\n1000000\n', '4\n3 3 3 3\n', '3\n1 2 4\n', '5\n0 0 0 0 0\n',
            arr(rng, 10, 0, 15), arr(rng, 100, 0, 1000), arr(rng, 300, 0, 10**6),
            arr(rng, 30000, 0, 255)]
