DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
Maintain an array of `n` values under `q` queries of three kinds:

- `1 a b x`: increase every value in positions `a..b` by `x`;
- `2 a b x`: set every value in positions `a..b` to `x`;
- `3 a b`: print the sum of the values in positions `a..b`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `t[1], ..., t[n]`: the initial values.
- Each of the next `q` lines contains a query in one of the formats above.

**Output**

For each query of the third kind, print the sum.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i], x ≤ 10^6
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Use a segment tree with lazy propagation that stores two pending operations per node: "set to v" and "add d".',
         'An assignment overrides (and clears) any pending addition; an addition on top of a pending assignment just increases the assigned value.']

SAMPLES = [('6 5\n2 3 1 1 5 3\n3 3 5\n1 2 4 2\n3 3 5\n2 2 4 5\n3 3 5\n', '7\n11\n15\n')]


def case(rng, n, q, vmax, add_bias=0.4):
    x = [rng.randint(1, vmax) for _ in range(n)]
    lines = []
    for _ in range(q):
        a = rng.randint(1, n)
        b = rng.randint(a, n)
        r = rng.random()
        if r < add_bias:
            lines.append(f'1 {a} {b} {rng.randint(1, vmax)}')
        elif r < add_bias + 0.25:
            lines.append(f'2 {a} {b} {rng.randint(1, vmax)}')
        else:
            lines.append(f'3 {a} {b}')
    return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 4\n5\n1 1 1 3\n3 1 1\n2 1 1 1\n3 1 1\n',
            case(rng, 5, 30, 10), case(rng, 50, 300, 1000), case(rng, 1000, 2000, 10**6),
            case(rng, 2000, 1500, 5), case(rng, 2000, 2000, 100),
            case(rng, 8000, 8000, 100, add_bias=0.6),
            '200000 200000\n' + ' '.join(['1'] * 200000) + '\n' + ('1 1 200000 1\n' * 100000) + ('3 1 200000\n' * 100000)]
