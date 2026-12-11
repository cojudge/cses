DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Fibonacci numbers are defined by `F[0] = 0`, `F[1] = 1`, and `F[n] = F[n-1] + F[n-2]` for `n ≥ 2`. Given `n`, compute `F[n]` modulo `1\,000\,000\,007`.

**Input**

- The only input line contains `n`.

**Output**

Print `F[n]` modulo `1\,000\,000\,007`.

**Constraints:**

- 0 ≤ n ≤ 10^18
'''

HINTS = ['Fast doubling computes (F[k], F[k+1]) from (F[k/2], F[k/2+1]) in O(log n) steps using F[2k] = F[k]*(2*F[k+1]-F[k]) and F[2k+1] = F[k]^2+F[k+1]^2.']

SAMPLES = [('10\n', '55\n')]


def gen(rng):
    tests = ['0\n', '1\n', '2\n', '3\n', '100\n', '1000\n']
    tests.append(f'{rng.randint(0, 10**18)}\n')
    tests.append('1000000000000000000\n')
    tests.append(f'{rng.randint(0, 1000000)}\n')
    return tests


def solve(inp):
    mod = 1000000007
    n = int(inp.split()[0])

    def fib_pair(k):
        if k == 0:
            return (0, 1)
        a, b = fib_pair(k >> 1)
        c = a * ((2 * b - a) % mod) % mod
        d = (a * a + b * b) % mod
        return (c, d) if k % 2 == 0 else (d, (c + d) % mod)

    return f'{fib_pair(n)[0]}\n'
