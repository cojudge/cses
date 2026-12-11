DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
`n` children numbered `1, 2, ..., n` stand in a circle. Going around the circle, every second child is removed (child 2 first, then 4, and so on, continuing around the circle with the remaining children) until nobody is left.

Answer `q` queries: with `n` children, which child is the `k`-th one to be removed?

**Input**

- The first line contains `q`.
- Each of the next `q` lines contains two integers `n` and `k`.

**Output**

For each query, print the number of the `k`-th removed child.

**Constraints:**

- 1 ≤ q ≤ 10^5
- 1 ≤ k ≤ n ≤ 10^9
'''

HINTS = ['In the first pass around the circle the children 2, 4, 6, ... are removed, so for k ≤ ⌊n/2⌋ the answer is 2k.',
         'Otherwise recurse on the ⌈n/2⌉ remaining children; relabel them (their order depends on whether n is even or odd).']

SAMPLES = [('4\n7 1\n7 3\n2 2\n1337 1313\n', '2\n6\n1\n1107\n')]


def gen(rng):
    tests = ['1\n1 1\n', '6\n2 1\n2 2\n3 1\n3 2\n3 3\n4 4\n']
    small = [(n, k) for n in range(1, 31) for k in range(1, n + 1)]
    tests.append(f'{len(small)}\n' + ''.join(f'{n} {k}\n' for n, k in small))
    qs = []
    for _ in range(2000):
        n = rng.randint(1, 1000)
        qs.append((n, rng.randint(1, n)))
    tests.append(f'{len(qs)}\n' + ''.join(f'{n} {k}\n' for n, k in qs))
    qs = []
    for _ in range(15000):
        n = rng.choice([10**6, rng.randint(1, 10**6), 2**19, 2**19 + 1])
        k = rng.choice([n, n - 1, 1, rng.randint(1, n), rng.randint(max(1, n - 1000), n)])
        qs.append((n, max(1, k)))
    tests.append(f'{len(qs)}\n' + ''.join(f'{n} {k}\n' for n, k in qs))
    return tests

