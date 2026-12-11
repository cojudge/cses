DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, count its increasing subsequences: subsequences (obtained by deleting elements without changing the order of the rest) in which every element is larger than the previous one. Two subsequences that use different positions are counted separately even if their values are equal. Print the count modulo `1\\,000\\,000\\,007`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the number of increasing subsequences modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['For each element, the subsequences ending with it are itself plus those ending with a smaller earlier element. Coordinate-compress values and query prefix sums with a Fenwick tree.']

SAMPLES = [('3\n2 1 3\n', '5\n')]


def gen(rng):
    tests = [
        '1\n7\n',
        '5\n3 3 3 3 3\n',
        '3\n2 1 3\n',
        '5\n5 4 3 2 1\n',
        '5\n1 2 3 4 5\n',
        '8\n7 3 5 3 6 2 9 8\n',
    ]
    m = 200000
    vals = [rng.randint(1, 100) for _ in range(m)]
    tests.append(f'{m}\n' + ' '.join(map(str, vals)) + '\n')
    tests.append(f'{m}\n' + ' '.join(str(i + 1) for i in range(m)) + '\n')
    # One maximum-size test.
    vals = [rng.randint(1, 1000) for _ in range(200000)]
    tests.append('200000\n' + ' '.join(map(str, vals)) + '\n')
    return tests


def solve(inp):
    MOD = 1000000007
    data = list(map(int, inp.split()))
    n = data[0]
    x = data[1:1 + n]

    # Coordinate compression, Fenwick tree of subsequence counts by value.
    values = sorted(set(x))
    comp = {v: i + 1 for i, v in enumerate(values)}
    size = len(values) + 2
    bit = [0] * size

    def bit_sum(i):
        s = 0
        while i > 0:
            s = (s + bit[i]) % MOD
            i -= i & -i
        return s

    def bit_add(i, delta):
        while i < size:
            bit[i] = (bit[i] + delta) % MOD
            i += i & -i

    total = 0
    for v in x:
        c = comp[v]
        cur = (1 + bit_sum(c - 1)) % MOD  # only strictly smaller values
        bit_add(c, cur)
        total = (total + cur) % MOD
    return f'{total}\n'
