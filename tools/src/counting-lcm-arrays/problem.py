DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given `n` and `k`, count the arrays `a[1], ..., a[n]` of positive integers such that `lcm(a[i], a[i+1]) = k` for every adjacent pair. Print the count modulo `1,000,000,007`.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the following `t` lines contains `n` and `k`.

**Output**

- For each test case print the answer on its own line, modulo `1,000,000,007`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 2 ≤ n ≤ 10^9
- 1 ≤ k ≤ 10^9
'''

HINTS = ['Every a[i] must divide k. Factor k: for a prime power p^e consider the exponents in the array — each adjacent pair must reach exponent e at least once. Such sequences are counted by a 2x2 matrix power, independently per prime.']

SAMPLES = [('3\n3 4\n4 6\n1337 42\n', '11\n64\n602746233\n')]


def gen(rng):
    def make(cases):
        lines = [str(len(cases))]
        for n, k in cases:
            lines.append(f"{n} {k}")
        return '\n'.join(lines) + "\n"

    tests = [
        make([(2, 1), (3, 4), (4, 6), (5, 12)]),
        make([(10 ** 9, 720720), (999999937, 2), (2, 10 ** 9)]),
        make([(rng.randint(2, 100), rng.randint(1, 1000)) for _ in range(50)]),
    ]
    # One maximum-size test.
    tests.append(make([
        (rng.randint(2, 10 ** 9), rng.randint(1, 10 ** 9)) for _ in range(1000)
    ]))
    return tests
