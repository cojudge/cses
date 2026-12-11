DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Every nonnegative integer can be written as a sum of four squares of nonnegative integers (an application of Lagrange's four-square theorem). Given `n`, print four nonnegative integers `a, b, c, d` with `n = a^2 + b^2 + c^2 + d^2`. If there are several answers, print any of them.

**Input**

- The first line contains `t`, the number of test cases.
- Each of the next `t` lines contains one integer `n`.

**Output**

For each test case print four nonnegative integers `a b c d` whose squares sum to `n`.

**Constraints:**

- 1 ≤ t ≤ 1000
- 0 ≤ n ≤ 10^7
- the sum of all `n` over the test cases is at most 10^7
'''

HINTS = ['Precompute every integer up to the maximum `n` that is a sum of two squares, storing a witnessing pair. Then search for `a, b` so that the remainder is in the table.']

SAMPLES = [('3\n5\n30\n322266\n', '2 1 0 0\n1 2 3 4\n314 159 265 358\n')]


def gen(rng):
    tests = [
        '1\n0\n',
        '1\n10000000\n',
        '5\n1\n2\n3\n4\n7\n',
        '6\n7\n15\n28\n31\n63\n255\n',
        '3\n5\n30\n322266\n',
    ]
    # A bounded random test whose values sum to at most 10^7.
    vals = []
    total = 0
    while len(vals) < 100:
        v = rng.randint(0, 200000)
        if total + v > 10000000:
            v = 10000000 - total
        vals.append(v)
        total += v
        if total >= 10000000:
            break
    tests.append(f'{len(vals)}\n' + '\n'.join(map(str, vals)) + '\n')
    # One maximum test: t = 1000 values whose sum is exactly 10^7.
    tests.append('1000\n' + '\n'.join(['10000'] * 1000) + '\n')
    return tests
