DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` children at a party, and each child brought one gift. The gifts will be handed out so that every child receives a gift brought by somebody else (nobody receives their own gift). Count the number of ways to distribute the gifts in this way, modulo `1\,000\,000\,007`.

**Input**

- The only input line contains `n`.

**Output**

Print the number of valid distributions modulo `1\,000\,000\,007`.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['These are derangements. With D[0]=1 and D[1]=0, use D[k] = (k-1) * (D[k-1] + D[k-2]).']

SAMPLES = [('4\n', '9\n')]


def gen(rng):
    tests = ['1\n', '2\n', '3\n', '5\n', '10\n', '100\n', '100000\n']
    for _ in range(2):
        tests.append(f'{rng.randint(1, 1000)}\n')
    tests.append('1000000\n')
    return tests


def solve(inp):
    mod = 1000000007
    n = int(inp.split()[0])
    if n == 0:
        return '1\n'
    prev2, prev1 = 1, 0  # D[0], D[1]
    if n == 1:
        return '0\n'
    for k in range(2, n + 1):
        cur = (k - 1) * (prev1 + prev2) % mod
        prev2, prev1 = prev1, cur
    return f'{prev1}\n'
