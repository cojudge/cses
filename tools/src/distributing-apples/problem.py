DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` children and `m` identical apples to distribute among them. A distribution is described by how many apples each child receives; a child may receive zero apples. Count the number of different distributions modulo `1\,000\,000\,007`.

**Input**

- The only input line contains integers `n` and `m`.

**Output**

Print the number of distributions modulo `1\,000\,000\,007`.

**Constraints:**

- 1 ≤ n, m ≤ 10^6
'''

HINTS = ['Stars and bars: the answer is C(n+m-1, m) (equivalently C(n+m-1, n-1)). Precompute factorials up to n+m-1.']

SAMPLES = [('3 2\n', '6\n')]


def gen(rng):
    tests = [
        '1 1\n',
        '1 1000000\n',
        '1000000 1\n',
        '1000000 1000000\n',
        '2 3\n',
        '10 10\n',
    ]
    tests.append(f'{rng.randint(1, 10**6)} {rng.randint(1, 10**6)}\n')
    tests.append(f'{rng.randint(1, 100000)} {rng.randint(1, 100000)}\n')
    return tests


def solve(inp):
    mod = 1000000007
    data = inp.split()
    n = int(data[0]); m = int(data[1])

    def fact_mod(k):
        result = 1
        for i in range(2, k + 1):
            result = result * i % mod
        return result

    total = n + m - 1
    ans = fact_mod(total)
    ans = ans * pow(fact_mod(m), mod - 2, mod) % mod
    ans = ans * pow(fact_mod(n - 1), mod - 2, mod) % mod
    return f'{ans}\n'
