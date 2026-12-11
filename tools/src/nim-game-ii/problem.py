DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` heaps of sticks, and two players move alternately. On a move, a player chooses a non-empty heap and removes `1`, `2`, or `3` sticks from it (but not more than the heap contains). The player who removes the last stick overall wins. Both players play optimally; for each test case, determine whether the first or the second player wins.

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

HINTS = ['For a single heap the Grundy numbers repeat 0, 1, 2, 3, so a heap of size x has Grundy number x mod 4. Xor those Grundy numbers.']

SAMPLES = [('3\n4\n5 7 2 5\n2\n4 1\n3\n4 4 4\n', 'first\nfirst\nsecond\n')]


def gen(rng):
    tests = [
        '1\n1\n4\n',
        '3\n1\n1\n1\n2\n1\n3\n',
        '4\n1\n8\n1\n9\n1\n12\n1\n13\n',
        '1\n3\n4 4 4\n',
        '1\n5\n1000000000 999999999 3 8 7\n',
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
            xorsum ^= int(data[idx]) % 4
            idx += 1
        out.append('first' if xorsum != 0 else 'second')
    return '\n'.join(out) + '\n'
