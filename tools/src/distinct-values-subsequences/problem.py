DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, count the non-empty subsequences in which all values are different. A subsequence keeps the original order and may skip elements; subsequences are distinguished by the positions chosen, so equal value lists taken from different positions count separately.

Print the answer modulo `10^9 + 7`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

One integer: the number of such subsequences modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Order does not matter for distinctness. Group equal values: a value occurring c times can be skipped or taken from any of c positions.']

SAMPLES = [('4\n1 2 1 3\n', '11\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    n = 30000
    return [
        '1\n5\n', '3\n7 7 7\n', '5\n1 2 3 4 5\n',
        f'10\n{line(ints(rng, 10, 1, 4))}\n', f'100\n{line(ints(rng, 100, 1, 30))}\n',
        f'10000\n{line(ints(rng, 10000, 1, 10**6))}\n',
        f'20000\n{line(ints(rng, 20000, 1, 10**6))}\n',
        f'{n}\n{line([1] * n)}\n',
    ]
