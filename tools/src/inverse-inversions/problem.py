DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Construct a permutation of `1, 2, ..., n` with exactly `k` inversions. An inversion is a pair of positions `i < j` with `p[i] > p[j]`.

**Input**

A single line with two integers `n` and `k`.

**Output**

The permutation on one line. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^6
- 0 ≤ k ≤ n(n−1)/2
'''

HINTS = [
    'Placing the largest remaining number first creates one inversion with every number placed after it.',
    'Go position by position: if k is at least (remaining count − 1), put the largest remaining number; otherwise put the smallest.',
]

SAMPLES = [('5 4\n', '1 5 2 4 3\n')]


def gen(rng):
    tests = [(1, 0), (2, 0), (2, 1), (5, 10), (6, 7), (7, 1), (1000, rng.randint(0, 499500)),
             (12000, rng.randint(0, 12000 * 11999 // 2)),
             (400000, 400000 * 399999 // 4)]
    return [f'{n} {k}\n' for n, k in tests]
