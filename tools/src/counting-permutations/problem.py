DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A permutation of `1, 2, ..., n` is called *beautiful* if no two adjacent elements differ by exactly `1` (in absolute value). Count the beautiful permutations modulo `1\\,000\\,000\\,007`.

**Input**

- The only input line contains `n`.

**Output**

Print the number of beautiful permutations modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ n ≤ 1000
'''

HINTS = ['Use inclusion-exclusion over the adjacencies {|i, i+1|} that appear as neighbours. Gluing k chosen adjacencies leaves n-k blocks, each non-singleton block orientable in 2 ways.']

SAMPLES = [('5\n', '14\n')]


def gen(rng):
    tests = [f'{n}\n' for n in (1, 2, 3, 4, 5, 6, 7, 10, 100)]
    for _ in range(3):
        tests.append(f'{rng.randint(11, 500)}\n')
    # One maximum-size test.
    tests.append('1000\n')
    return tests


def solve(inp):
    MOD = 1000000007
    n = int(inp.split()[0])
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (n + 1)
    if n:
        inv_fact[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

    def choose(nn, kk):
        if kk < 0 or kk > nn:
            return 0
        return fact[nn] * inv_fact[kk] % MOD * inv_fact[nn - kk] % MOD

    pow2 = [1] * (n + 1)
    for i in range(1, n + 1):
        pow2[i] = pow2[i - 1] * 2 % MOD

    total = 0
    for k in range(n):
        if k == 0:
            ways = 1
        else:
            ways = 0
            for t in range(1, min(k, n - k) + 1):
                ways = (ways + choose(k - 1, t - 1) * choose(n - k, t) % MOD * pow2[t]) % MOD
        term = fact[n - k] * ways % MOD
        total = (total + term) % MOD if k % 2 == 0 else (total - term) % MOD
    return f'{total % MOD}\n'
