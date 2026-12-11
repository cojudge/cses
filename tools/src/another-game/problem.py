DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` heaps of coins, and two players move alternately. On a move, a player selects a nonempty group of the non-empty heaps and removes exactly one coin from each selected heap. The player who removes the last coin overall wins. Both players play optimally; for each test case, determine whether the first or the second player wins.

**Input**

- The first line contains `t`, the number of test cases.
- Each test case consists of a line with `n`, followed by a line with `n` integers `x[1], ..., x[n]`, the heap sizes.

**Output**

For each test case, print `first` if the first player wins and `second` otherwise, one answer per line.

**Constraints:**

- 1 ≤ t ≤ 2·10^5
- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- the sum of all `n` over test cases is at most 2·10^5
'''

HINTS = ['Look at positions where every heap size is even: what parity pattern must any move create there, and what move restores it?']

SAMPLES = [('3\n3\n1 2 3\n2\n2 2\n4\n5 5 4 5\n', 'first\nsecond\nfirst\n')]


def gen(rng):
    tests = [
        '1\n1\n1\n',
        '1\n1\n2\n',
        '1\n3\n2 4 6\n',
        '1\n2\n2 3\n',
        '1\n2\n1000000000 999999999\n',
        '1\n4\n1000000000 2 4 6\n',
    ]
    # All heaps even.
    tests.append('1\n1000\n' + ' '.join(str(2 * rng.randint(1, 500000000)) for _ in range(1000)) + '\n')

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
        any_odd = False
        for _ in range(nn):
            if int(data[idx]) % 2 == 1:
                any_odd = True
            idx += 1
        out.append('first' if any_odd else 'second')
    return '\n'.join(out) + '\n'
