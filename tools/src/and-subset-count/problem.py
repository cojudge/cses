DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers. For every `k = 0, 1, ..., n`, count the non-empty subsets of the array (subsets of positions, so equal values are distinguished) whose bitwise and equals `k`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`.

**Output**

`n + 1` integers: the counts for `k = 0, 1, ..., n`, each modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ a[i] ≤ n
'''

HINTS = [
    'If g[m] elements are supersets of m, then 2^g[m] - 1 non-empty subsets have an and that is a superset of m.',
    'Compute g with a sum over supersets, then undo the "superset" relation with the inverse (Möbius) transform to get exact counts.',
]

SAMPLES = [('4\n3 1 3 4\n', '7 4 0 3 1\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    tests = ['1\n0\n', '1\n1\n', '3\n3 3 3\n', '2\n1 2\n', '5\n0 0 0 0 0\n']
    for n in (8, 15, 1000):
        tests.append(arr(rng, n, 0, n))
    n = 50000
    tests.append(arr(rng, n, n - 300, n))
    return tests
