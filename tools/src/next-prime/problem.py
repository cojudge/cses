DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
For each given integer `n`, find the smallest prime number that is strictly greater than `n`.

**Input**

- The first line contains `t`, the number of test cases.
- After that, there are `t` lines. Each line contains one integer `n`.

**Output**

For every test case, print the next prime after `n` on its own line.

**Constraints:**

- 1 ≤ t ≤ 20
- 1 ≤ n ≤ 10^12
'''

HINTS = ['Test successive odd candidates above n. Deterministic Miller-Rabin with the first few prime bases is exact far beyond 10^12, and prime gaps there are only a few hundred.']

SAMPLES = [('5\n1\n2\n3\n42\n1337\n', '2\n3\n5\n43\n1361\n')]


def gen(rng):
    tests = [
        '1\n1\n',
        '1\n2\n',
        '1\n3\n',
        '3\n14\n15\n16\n',
        '1\n999983\n',
        '1\n1000000000000\n',
    ]
    tests.append('5\n' + '\n'.join(str(rng.randint(1, 10**6)) for _ in range(5)) + '\n')
    # One maximum-size test: t = 20 values close to 10^12.
    tests.append('20\n' + '\n'.join(str(rng.randint(10**11, 10**12)) for _ in range(20)) + '\n')
    return tests


def solve(inp):
    # Deterministic Miller-Rabin. Testing the first 12 prime bases is
    # exact for all n below 318,665,857,834,031,151,167,461, far beyond
    # any candidate that can occur here.
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

    def is_prime(m):
        if m < 2:
            return False
        for p in small_primes:
            if m % p == 0:
                return m == p
        d = m - 1
        s = 0
        while d % 2 == 0:
            d //= 2
            s += 1
        for a in small_primes:
            x = pow(a, d, m)
            if x == 1 or x == m - 1:
                continue
            for _ in range(s - 1):
                x = x * x % m
                if x == m - 1:
                    break
            else:
                return False
        return True

    data = inp.split()
    out = []
    for tok in data[1:1 + int(data[0])]:
        candidate = int(tok) + 1
        if candidate > 2 and candidate % 2 == 0:
            candidate += 1
        while not is_prime(candidate):
            candidate += 2
        out.append(str(candidate))
    return '\n'.join(out) + '\n'
