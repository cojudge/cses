DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
Maintain an array of `n` values under `q` queries of two kinds:

- `1 a b`: add `1` to the value at position `a`, `2` to the value at position `a+1`, `3` to position `a+2`, and so on, up to `b − a + 1` added at position `b`;
- `2 a b`: print the sum of the values in positions `a..b`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `t[1], ..., t[n]`: the initial values.
- Each of the next `q` lines contains a query `1 a b` or `2 a b`.

**Output**

For each query of the second kind, print the sum.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i] ≤ 10^6
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['An update adds an arithmetic progression. The sum of two progressions is again a progression, so a lazy tag (first term, common difference) can be composed by adding.',
         'A progression with first term f and difference d over len elements sums to f·len + d·len·(len−1)/2; when pushing down, the right child starts at f + d·(length of the left child).']

SAMPLES = [('5 3\n4 2 3 1 7\n2 1 5\n1 1 5\n2 1 5\n', '17\n32\n')]


def case(rng, n, q, vmax, upd=0.5):
    x = [rng.randint(1, vmax) for _ in range(n)]
    lines = []
    for _ in range(q):
        a = rng.randint(1, n)
        b = rng.randint(a, n)
        lines.append(f'{1 if rng.random() < upd else 2} {a} {b}')
    return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 3\n5\n1 1 1\n1 1 1\n2 1 1\n',
            case(rng, 5, 30, 10), case(rng, 60, 300, 1000), case(rng, 1000, 2000, 10**6),
            case(rng, 2000, 1500, 3), case(rng, 2000, 2000, 100),
            case(rng, 6000, 6000, 100, upd=0.6),
            '200000 200000\n' + ' '.join(['1'] * 200000) + '\n' + ('1 1 200000\n' * 100000) + ('2 1 200000\n' * 100000)]
