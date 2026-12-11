DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
For each query you are given integers `a` and `b` and must evaluate `a^b` modulo `1\,000\,000\,007`. Note that `0^0` is defined to be `1` for this problem.

**Input**

- The first line contains `n`, the number of queries.
- After that, there are `n` lines. Each line contains integers `a` and `b`.

**Output**

For every query, print `a^b` modulo `1\,000\,000\,007` on its own line.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ a, b ≤ 10^9
'''

HINTS = ['Binary exponentiation evaluates a power in O(log b) multiplications; reduce modulo 10^9+7 after every multiplication.']

SAMPLES = [('3\n3 4\n2 8\n123 123\n', '81\n256\n921450052\n')]


def gen(rng):
    tests = [
        '1\n0 0\n',
        '1\n0 5\n',
        '1\n5 0\n',
        '2\n1000000000 1000000000\n1000000000 1\n',
        '4\n1 1000000000\n2 10\n999999999 999999999\n1000000000 2\n',
    ]
    tests.append('100\n' + '\n'.join(f'{rng.randint(0, 20)} {rng.randint(0, 20)}' for _ in range(100)) + '\n')
    tests.append('1000\n' + '\n'.join(f'{rng.randint(0, 10**9)} {rng.randint(0, 10**9)}' for _ in range(1000)) + '\n')
    n = 12000
    tests.append(f'{n}\n' + '\n'.join(f'{rng.randint(0, 10**6)} {rng.randint(0, 10**6)}' for _ in range(n)) + '\n')
    return tests


def solve(inp):
    data = inp.split()
    mod = 1000000007
    out = []
    it = iter(data)
    n = int(next(it))
    for _ in range(n):
        a = int(next(it)); b = int(next(it))
        out.append(str(pow(a, b, mod)))
    return '\n'.join(out) + '\n'
