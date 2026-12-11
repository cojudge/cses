DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
Let `sigma(i)` denote the sum of the positive divisors of `i`. For example, `sigma(12) = 1+2+3+4+6+12 = 28`. Compute `sigma(1) + sigma(2) + ... + sigma(n)` modulo `1\,000\,000\,007`.

**Input**

- The only input line contains `n`.

**Output**

Print the required sum modulo `1\,000\,000\,007`.

**Constraints:**

- 1 ≤ n ≤ 10^12
'''

HINTS = ['Swap the summation order: divisor d contributes d * floor(n/d). The quotient floor(n/d) stays constant on long intervals, so group those intervals.']

SAMPLES = [('5\n', '21\n')]


def gen(rng):
    tests = ['1\n', '2\n', '10\n', '100\n', '1000\n', '1000000\n', '123456789\n']
    for _ in range(3):
        tests.append(f'{rng.randint(1, 10**6)}\n')
    tests.append('1000000000000\n')
    return tests


def solve(inp):
    mod = 1000000007
    n = int(inp.split()[0])
    ans = 0
    left = 1
    while left <= n:
        q = n // left
        right = n // q
        block_sum = (left + right) * (right - left + 1) // 2
        ans = (ans + (block_sum % mod) * (q % mod)) % mod
        left = right + 1
    return f'{ans}\n'
