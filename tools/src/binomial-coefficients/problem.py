DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given `n` queries. Each query asks for the binomial coefficient `C(a, b) = a! / (b! (a-b)!)` modulo `1\,000\,000\,007`, where `0 ≤ b ≤ a` always holds in the input.

**Input**

- The first line contains `n`, the number of queries.
- After that, there are `n` lines, each containing integers `a` and `b`.

**Output**

For every query, print `C(a, b)` modulo `1\,000\,000\,007` on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ b ≤ a ≤ 10^6
'''

HINTS = ['Precompute factorials and inverse factorials modulo the prime 10^9+7 up to the largest a; each query is then three array lookups and two multiplications.']

SAMPLES = [('3\n5 3\n8 1\n9 5\n', '10\n8\n126\n')]


def gen(rng):
    tests = [
        '3\n0 0\n1 0\n1 1\n',
        '2\n1000000 0\n1000000 1000000\n',
        '2\n1000000 1\n1000000 999999\n',
        '3\n1000000 500000\n999999 500000\n123456 789\n',
    ]
    tests.append('100\n' + '\n'.join(
        (lambda a: f'{a} {rng.randint(0, a)}')(rng.randint(0, 100)) for _ in range(100)) + '\n')
    def medium(nn, hi):
        lines = []
        for _ in range(nn):
            a = rng.randint(0, hi)
            lines.append(f'{a} {rng.randint(0, a)}')
        return f'{nn}\n' + '\n'.join(lines) + '\n'
    tests.append(medium(15000, 10**6))
    return tests


def solve(inp):
    mod = 1000000007
    data = list(map(int, inp.split()))
    n = data[0]
    queries = [(data[1 + 2 * i], data[2 + 2 * i]) for i in range(n)]
    max_a = max((a for a, _ in queries), default=0)
    fact = [1] * (max_a + 1)
    for i in range(2, max_a + 1):
        fact[i] = fact[i - 1] * i % mod
    inv_fact = [1] * (max_a + 1)
    if max_a >= 0:
        inv_fact[max_a] = pow(fact[max_a], mod - 2, mod)
        for i in range(max_a, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % mod
    out = []
    for a, b in queries:
        out.append(str(fact[a] * inv_fact[b] % mod * inv_fact[a - b] % mod))
    return '\n'.join(out) + '\n'
