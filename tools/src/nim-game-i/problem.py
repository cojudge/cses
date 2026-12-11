DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` heaps of sticks. Two players move alternately; on a move a player chooses a non-empty heap and removes any positive number of sticks from it. The player who removes the last stick overall wins. Both players play optimally. For each test case, determine whether the first or the second player has a winning strategy.

**Input**

- The first line contains `t`, the number of test cases.
- Each test case consists of a line with `n`, followed by a line with `n` integers `x[1], ..., x[n]`, the heap sizes.

**Output**

For each test case print `first` if the first player wins and `second` otherwise, one answer per line.

**Constraints:**

- 1 ≤ t ≤ 2·10^5
- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- the sum of all `n` over test cases is at most 2·10^5
'''

HINTS = ['This is normal Nim: compute the xor of all heap sizes. The first player wins exactly when the xor is nonzero.']

SAMPLES = [('3\n4\n5 7 2 5\n2\n4 1\n3\n3 5 6\n', 'first\nfirst\nsecond\n')]


def gen(rng):
    tests = [
        '1\n1\n2\n',
        '1\n1\n1\n',
        '1\n3\n1 2 3\n',
        '1\n2\n5 5\n',
        '1\n2\n4 4\n',
        '3\n4\n5 7 2 5\n2\n4 1\n3\n3 5 6\n',
    ]

    def random_tests(t, max_n, max_x):
        parts = [str(t)]
        for _ in range(t):
            nn = rng.randint(1, max_n)
            parts.append(str(nn))
            parts.append(' '.join(str(rng.randint(1, max_x)) for _ in range(nn)))
        return '\n'.join(parts) + '\n'

    tests.append(random_tests(100, 10, 20))
    tests.append(random_tests(200, 50, 10**9))

    # One maximum-size test: sum of n equals 2*10^5.
    parts = ['200']
    for _ in range(200):
        parts.append('100')
        parts.append(' '.join(str(rng.randint(1, 10**6)) for _ in range(100)))
    tests.append('\n'.join(parts) + '\n')
    return tests


def solve(inp):
    data = inp.split()
    out = []
    idx = 1
    for _ in range(int(data[0])):
        nn = int(data[idx]); idx += 1
        xorsum = 0
        for _ in range(nn):
            xorsum ^= int(data[idx]); idx += 1
        out.append('first' if xorsum != 0 else 'second')
    return '\n'.join(out) + '\n'
