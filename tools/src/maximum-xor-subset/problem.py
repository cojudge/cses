DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers. Choose a subset of its elements (possibly empty) so that the xor of the chosen elements is as large as possible, and print that xor.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

The largest possible xor of a subset.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ x[i] ≤ 10^9
'''

HINTS = [
    'Build a xor basis (Gaussian elimination over GF(2)) of the numbers: at most 30 vectors.',
    'Greedily go through the basis from the highest leading bit and take a vector if it increases the current value.',
]

SAMPLES = [('4\n1 6 12 6\n', '13\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1\n0\n', '1\n1000000000\n', '3\n7 7 7\n', '2\n536870912 536870911\n',
            arr(rng, 6, 0, 15), arr(rng, 20, 0, 1000), arr(rng, 30, 0, 10**9),
            '5\n' + ' '.join(str(1 << i) for i in (29, 3, 17, 0, 9)) + '\n',
            arr(rng, 30000, 0, 1 << 20)]


def basis_of(nums):
    basis = []
    for x in nums:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return basis


def solve(inp):
    d = list(map(int, inp.split()))
    best = 0
    for b in basis_of(d[1:d[0] + 1]):
        best = max(best, best ^ b)
    return f'{best}\n'
