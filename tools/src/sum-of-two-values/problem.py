DIFFICULTY = 'Easy'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers and a target value `x`. Find two elements at different positions whose sum is exactly `x`, and print their positions (1-indexed).

If there are several answers, print any of them. If no such pair exists, print `IMPOSSIBLE`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `a[1], ..., a[n]`.

**Output**

Two integers: the positions of the chosen values, or `IMPOSSIBLE` if there is no solution.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x, a[i] ≤ 10^9
'''

HINTS = ['Scan left to right and remember the positions of values seen so far in a hash map; look up x - a[i] before inserting a[i].']

SAMPLES = [('4 8\n2 7 5 1\n', '2 4\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, x, hi):
        return f'{n} {x}\n{line(ints(rng, n, 1, hi))}\n'
    tests = [
        '1 2\n1\n', '2 2\n1 1\n', '3 10\n5 1 2\n', '4 10\n5 5 1 2\n',
        '2 1000000000\n500000000 500000000\n', '2 3\n1 1\n',
    ]
    tests.append(case(10, 15, 10))
    tests.append(case(30, 40, 30))
    tests.append(case(2000, 10**9, 10**9))
    # large guaranteed-possible case: choose two far-apart positions
    n = 120000
    a = ints(rng, n, 1, 5 * 10**5)
    i, j = 12345, 23456
    x = a[i] + a[j]
    tests.append(f'{n} {x}\n{line(a)}\n')
    # impossible case: all values even, x odd
    tests.append(f'120000 999999\n{line([500000] * 120000)}\n')
    return tests
