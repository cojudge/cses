DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
`n` people want to ride an elevator to the top floor of a building. Person `i` weighs `w[i]`, and the total weight of the people in the elevator during one ride may not exceed `x`.

What is the smallest number of rides needed to bring everybody up?

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `w[1], w[2], ..., w[n]`.

**Output**

The minimum number of rides.

**Constraints:**

- 1 ≤ n ≤ 20
- 1 ≤ x ≤ 10^9
- 1 ≤ w[i] ≤ x
'''

HINTS = [
    'Use a DP over subsets of people: for every subset, store the fewest rides needed and, among those, the smallest weight of the last (partially filled) ride.',
    'Extend a subset by one more person: they either fit into the last ride or start a new one.',
]

SAMPLES = [('4 10\n4 8 6 1\n', '2\n')]


def arr(rng, n, x, lo, hi):
    return f'{n} {x}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return [
        '1 1\n1\n', '1 1000000000\n1000000000\n', '3 10\n3 3 3\n',
        '20 1000000000\n' + ' '.join(['1000000000'] * 20) + '\n',
        '20 20\n' + ' '.join(['1'] * 20) + '\n',
        '6 10\n3 3 3 3 4 4\n',                 # 2 rides: 3+3+4, 3+3+4
        '9 12\n5 5 5 4 4 4 3 3 3\n',
        arr(rng, 8, 100, 1, 100), arr(rng, 15, 10**9, 1, 10**9),
        arr(rng, 20, 1000, 100, 600), arr(rng, 20, 10**9, 10**8, 4 * 10**8),
        arr(rng, 20, 50, 1, 50),
    ]
