DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers. Process `m` operations of two kinds:

- `1 a b`: reverse the subarray `x[a..b]`;
- `2 a b`: print the sum of the subarray `x[a..b]`.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `m` lines contains three integers `t`, `a`, `b` describing an operation.

**Output**

For each operation with `t = 2`, print the sum.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ m ≤ 10^5
- 0 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Use an implicit treap (a treap keyed by position): split out [a, b], operate on that middle tree, and merge back.',
         'Store subtree sizes, subtree sums and a lazy "reversed" flag that swaps the children when pushed down.']

SAMPLES = [('8 3\n2 1 3 4 5 3 4 4\n2 2 4\n1 3 6\n2 2 4\n', '8\n9\n')]


def case(rng, n, m, vmax, long_ops=False):
    x = [rng.randint(0, vmax) for _ in range(n)]
    lines = []
    for _ in range(m):
        if long_ops:
            a = rng.randint(1, 100)
            b = rng.randint(n - 100, n)
        else:
            a = rng.randint(1, n)
            b = rng.randint(a, n)
        lines.append(f'{rng.randint(1, 2)} {a} {b}')
    return f'{n} {m}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 3\n5\n2 1 1\n1 1 1\n2 1 1\n', '3 4\n0 0 1000000000\n2 1 1\n1 1 3\n2 1 1\n2 3 3\n',
            case(rng, 10, 40, 10), case(rng, 300, 1000, 10**9), case(rng, 1000, 1000, 5),
            case(rng, 200000, 100000, 10, long_ops=True)]
