DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Count the sequences of length `n` whose elements come from `1, ..., k` (repetition allowed) and in which every value `1, ..., k` appears at least once, modulo `1\\,000\\,000\\,007`.

**Input**

- The only input line contains `n` and `k`.

**Output**

Print the count modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ k ≤ n ≤ 10^6
'''

HINTS = ['Inclusion-exclusion over the set of values that are missing: forcing a specific set of j values to be absent leaves (k-j)^n sequences.']

SAMPLES = [('6 4\n', '1560\n')]


def gen(rng):
    tests = [
        '1 1\n',
        '2 2\n',
        '3 2\n',
        '6 4\n',
        '10 5\n',
        '100 1\n',
        '1000000 1\n',
    ]
    for _ in range(3):
        n = rng.randint(50, 50000)
        k = rng.randint(1, n)
        tests.append(f'{n} {k}\n')
    # One maximum-size test.
    tests.append('1000000 1000000\n')
    return tests


def solve(inp):
    MOD = 1000000007
    n, k = map(int, inp.split()[:2])
    fact = [1] * (k + 1)
    for i in range(1, k + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv_fact = [1] * (k + 1)
    if k:
        inv_fact[k] = pow(fact[k], MOD - 2, MOD)
        for i in range(k, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

    total = 0
    for j in range(k + 1):
        comb = fact[k] * inv_fact[j] % MOD * inv_fact[k - j] % MOD
        term = comb * pow(k - j, n, MOD) % MOD
        total = (total + term) % MOD if j % 2 == 0 else (total - term) % MOD
    return f'{total % MOD}\n'
