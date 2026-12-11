DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
`n` children want to ride a Ferris wheel. Child `i` weighs `w[i]`. Every gondola carries one or two children, and the total weight in a gondola must not exceed `x`.

Find the minimum number of gondolas needed to carry all children.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `w[1], ..., w[n]`: the weights.

**Output**

One integer: the minimum number of gondolas.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x ≤ 10^9
- 1 ≤ w[i] ≤ x
'''

HINTS = ['Sort the weights. The heaviest child either rides alone or pairs with the lightest child; try the lightest one.']

SAMPLES = [('4 10\n7 2 3 9\n', '3\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, x, lo, hi):
        return f'{n} {x}\n{line(ints(rng, n, lo, min(hi, x)))}\n'
    return [
        '1 5\n5\n', '2 10\n5 5\n', '3 10\n6 6 6\n', '4 10\n1 1 1 1\n',
        case(8, 20, 1, 20), case(15, 30, 1, 30), case(1000, 100, 1, 100),
        case(100000, 10**6, 1, 10**6),
    ]
