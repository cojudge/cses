DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
An array of length `n` has every value between 1 and `m`, and any two adjacent values differ by at most 1. You only know part of it: a value `0` means that position is unknown, any other value is known.

Count the arrays that are consistent with the description, modulo 10^9+7.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `x[1], ..., x[n]`, where `0` marks an unknown value.

**Output**

The number of matching arrays modulo 10^9+7.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 100
- 0 ≤ x[i] ≤ m
'''

HINTS = ['Let ways[i][v] be the number of ways for the first i positions with value v at position i. It is the sum of ways[i-1][v-1], ways[i-1][v], ways[i-1][v+1].']

SAMPLES = [('3 5\n2 0 2\n', '3\n')]


def gen(rng):
    def case(n, m, pk):
        a = []
        v = rng.randint(1, m)
        for _ in range(n):
            a.append(v if rng.random() < pk else 0)
            v = min(m, max(1, v + rng.randint(-1, 1)))
        return f'{n} {m}\n' + ' '.join(map(str, a)) + '\n'
    return [
        '1 1\n0\n', '1 1\n1\n', '1 5\n0\n', '2 3\n1 3\n', '3 3\n0 0 0\n',
        '5 1\n0 0 0 0 0\n', '4 4\n1 0 0 4\n',
        case(10, 5, 0.4), case(1000, 20, 0.1), case(50000, 100, 0.01),
        '100000 100\n' + ' '.join(['0'] * 100000) + '\n',
        case(100000, 100, 0.0005),
    ]
