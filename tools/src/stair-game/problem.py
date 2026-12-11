DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A staircase has stairs `1, 2, ..., n`, and stair `i` initially has `p[i]` balls. Players move alternately. A move consists of choosing a stair `k` with `k ≠ 1` that contains at least one ball, and moving any positive number of its balls to stair `k-1`. Balls on stair `1` can never be moved. The player who makes the last move wins; if no move is possible at all, the second player wins. Both players play optimally. For each test case, determine the winner.

**Input**

- The first line contains `t`, the number of test cases.
- Each test case consists of a line with `n`, followed by a line with `n` integers `p[1], ..., p[n]`, the initial numbers of balls.

**Output**

For each test case print `first` if the first player wins and `second` otherwise, one answer per line.

**Constraints:**

- 1 ≤ t ≤ 2·10^5
- 1 ≤ n ≤ 2·10^5
- 0 ≤ p[i] ≤ 10^9
- the sum of all `n` over test cases is at most 2·10^5
'''

HINTS = ['Only balls on even-numbered stairs matter: xor the pile sizes on stairs 2, 4, 6, ... . The first player wins exactly when this xor is nonzero.']

SAMPLES = [('3\n3\n0 2 1\n4\n1 1 1 1\n2\n5 3\n', 'first\nsecond\nfirst\n')]


def gen(rng):
    tests = [
        '1\n1\n0\n',
        '1\n1\n100\n',
        '1\n2\n0 5\n',
        '1\n2\n5 0\n',
        '1\n4\n7 3 0 3\n',
        '3\n3\n0 2 1\n4\n1 1 1 1\n2\n5 3\n',
    ]

    def random_tests(t, max_n, max_p):
        parts = [str(t)]
        for _ in range(t):
            nn = rng.randint(1, max_n)
            parts.append(str(nn))
            parts.append(' '.join(str(rng.randint(0, max_p)) for _ in range(nn)))
        return '\n'.join(parts) + '\n'

    tests.append(random_tests(100, 10, 20))
    tests.append(random_tests(200, 50, 10**9))

    parts = ['200']
    for _ in range(200):
        parts.append('100')
        parts.append(' '.join(str(rng.randint(0, 10**6)) for _ in range(100)))
    tests.append('\n'.join(parts) + '\n')
    return tests


def solve(inp):
    data = inp.split()
    out = []
    idx = 1
    for _ in range(int(data[0])):
        nn = int(data[idx]); idx += 1
        xorsum = 0
        for i in range(nn):
            value = int(data[idx]); idx += 1
            # Stair i+1 (1-based). Only even-numbered stairs contribute.
            if i % 2 == 1:
                xorsum ^= value
        out.append('first' if xorsum != 0 else 'second')
    return '\n'.join(out) + '\n'
