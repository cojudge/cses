DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
Given `n` integers, report for each of them how many positive divisors it has. For example, `18` has the six divisors `1, 2, 3, 6, 9, 18`.

**Input**

- The first line contains `n`.
- After that, there are `n` lines, each containing one integer `x`.

**Output**

For each integer, print its number of divisors on its own line, in the input order.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ x ≤ 10^6
'''

HINTS = ['Sieve-style counting up to the maximum query: for each d add one to all of its multiples.']

SAMPLES = [('3\n16\n17\n18\n', '5\n2\n6\n')]


def gen(rng):
    tests = [
        '1\n1\n',
        '6\n4 9 16 25 36 100\n',
        '3\n64 729 1000000\n',
        '4\n999983 999999 1000000 524288\n',
        '5\n1 2 6 12 720720\n',
    ]
    tests.append('100\n' + '\n'.join(str(rng.randint(1, 1000)) for _ in range(100)) + '\n')
    n = 500000
    tests.append(f'{n}\n' + '\n'.join(str(rng.randint(900000, 10**6)) for _ in range(n)) + '\n')
    return tests
