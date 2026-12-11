DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers. Each of its `2^n` subsets has a xor value (the empty subset has xor `0`). Write down all `2^n` values, counting a value once for every subset that produces it, and sort them.

Print the first `k` values of this sorted list.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

`k` integers: the `k` smallest subset xors in increasing order (with repetitions).

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k ≤ min(2^n, 2·10^5)
- 0 ≤ x[i] ≤ 10^9
'''

HINTS = [
    'If a xor basis has r vectors, each value of the span is produced by exactly 2^(n-r) subsets.',
    'Fully reduce the basis (each leading bit appears in only one vector). Then the j-th smallest value of the span is the xor of the vectors selected by the binary digits of j.',
]

SAMPLES = [('4 9\n3 5 14 8\n', '0 0 3 3 5 5 6 6 8\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    tests = ['1 1\n0\n', '1 2\n0\n', '1 2\n7\n', '3 8\n1 2 4\n', '5 32\n6 6 6 6 6\n',
             arr(rng, 10, 0, 15, head='10 1024'), arr(rng, 12, 0, 10**9, head='12 4000')]
    vals = [rng.randint(0, 10**9) for _ in range(17)]
    vals += [vals[0] ^ vals[5], vals[3] ^ vals[7] ^ vals[11], vals[16]]
    rng.shuffle(vals)
    tests.append('20 200000\n' + ' '.join(map(str, vals)) + '\n')
    tests.append('18 200000\n' + ' '.join(str(rng.randint(1 << b, (2 << b) - 1)) for b in range(12, 30)) + '\n')
    tests.append(arr(rng, 6000, 0, 1 << 20, head='6000 1000'))
    return tests


def solve(inp):
    d = list(map(int, inp.split()))
    n, k, a = d[0], d[1], d[2:2 + d[0]]
    if n <= 16:  # brute force
        vals = [0]
        for x in a:
            vals += [v ^ x for v in vals]
        vals.sort()
        return ' '.join(map(str, vals[:k])) + '\n'
    basis = []
    for x in a:
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
            basis.sort(reverse=True)
    r = len(basis)
    # all span values, sorted, each repeated 2^(n-r) times (only as many as needed)
    span = [0]
    for b in basis:
        span += [v ^ b for v in span]
        if len(span) > k:
            break
    span.sort()
    rep = 1 << min(n - r, 20)
    out = []
    for v in span:
        out.extend([v] * min(rep, k - len(out)))
        if len(out) >= k:
            break
    return ' '.join(map(str, out)) + '\n'
