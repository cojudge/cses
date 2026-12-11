DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers. Every subset of the array (including the empty subset, whose xor is `0`) has a xor value. How many different values can the xor of a subset take?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

The number of distinct subset xor values.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ x[i] ≤ 10^9
'''

HINTS = [
    'The subset xors form a vector space over GF(2).',
    'If a xor basis of the numbers has r vectors, the space has exactly 2^r elements.',
]

SAMPLES = [('3\n3 6 5\n', '4\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1\n0\n', '1\n5\n', '4\n9 9 9 9\n',
            '30\n' + ' '.join(str(1 << i) for i in range(30)) + '\n',
            arr(rng, 8, 0, 7), arr(rng, 12, 0, 10**9), arr(rng, 1000, 0, 255),
            arr(rng, 50000, 0, 1 << 16)]


def solve(inp):
    d = list(map(int, inp.split()))
    n = d[0]
    if n <= 16:  # brute force over all subsets
        vals = {0}
        for x in d[1:n + 1]:
            vals |= {v ^ x for v in vals}
        return f'{len(vals)}\n'
    basis = []
    for x in d[1:n + 1]:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    return f'{1 << len(basis)}\n'
