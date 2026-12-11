DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
A triangle number is a positive integer of the form `1 + 2 + ... + k` for some `k ≥ 1`; the first ones are `1, 3, 6, 10, 15`. Every positive integer can be written as a sum of triangle numbers, for example `42 = 21 + 21` and `1337 = 1326 + 10 + 1`.

For each given `n`, find the smallest number of triangle numbers (repetitions allowed) whose sum is `n`.

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains a positive integer `n`.

**Output**

For each test, print the smallest number of triangle numbers.

**Constraints:**

- 1 ≤ t ≤ 100
- 1 ≤ n ≤ 10^12
'''

HINTS = ['By Gauss (Eureka theorem) every positive integer is a sum of three triangle numbers, so the answer is 1, 2 or 3.',
         'n is a sum of two triangle numbers T(a) + T(b) iff 4n + 1 = (a+b+1)² + (a−b)², i.e. iff 4n + 1 is a sum of two squares: every prime ≡ 3 (mod 4) divides it to an even power.']

SAMPLES = [('5\n1\n2\n3\n42\n1337\n', '1\n2\n1\n2\n3\n')]


def gen(rng):
    tri = lambda k: k * (k + 1) // 2
    tests = ['3\n4\n5\n6\n', '1\n1000000000000\n']
    tests.append('30\n' + ''.join(f'{i}\n' for i in range(1, 31)))
    vals = [tri(1414213), tri(1414212) + 1, tri(1414213) - 1, tri(1000000) + tri(999999), 999999999989]
    vals += [rng.randint(1, 10**12) for _ in range(45)]
    vals += [tri(rng.randint(1, 1414213)) + tri(rng.randint(1, 1414213)) for _ in range(25)]
    vals = [v for v in vals if v <= 10**12]
    vals += [tri(rng.randint(1, 1414000)) for _ in range(100 - len(vals))]
    tests.append(f'{len(vals)}\n' + ''.join(f'{v}\n' for v in vals))
    vals = [rng.randint(10**12 - 10**6, 10**12) for _ in range(100)]
    tests.append('100\n' + ''.join(f'{v}\n' for v in vals))
    return tests
