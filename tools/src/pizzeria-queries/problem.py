DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` buildings in a row, numbered `1, 2, ..., n`, and each has a pizzeria. The pizza in building `i` costs `p[i]`, and delivering it from building `a` to building `b` costs `|a − b|` extra, so the total is `p[a] + |a − b|`.

Process `q` queries of two kinds:

- `1 k x`: the pizza price in building `k` becomes `x`;
- `2 k`: you are in building `k`; print the minimum total price of a pizza delivered to you.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `p[1], ..., p[n]`.
- Each of the next `q` lines contains a query `1 k x` or `2 k`.

**Output**

For each query of the second kind, print the answer.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ p[i], x ≤ 10^9
- 1 ≤ k ≤ n
'''

HINTS = ['For a pizzeria a ≤ k the price is (p[a] − a) + k; for a ≥ k it is (p[a] + a) − k.',
         'Keep two segment trees with minimums of p[a] − a and p[a] + a; a query takes a prefix minimum and a suffix minimum.']

SAMPLES = [('6 3\n8 6 4 5 7 5\n2 2\n1 5 1\n2 2\n', '5\n4\n')]


def case(rng, n, q, hi, upd=0.4):
    x = [rng.randint(1, hi) for _ in range(n)]
    lines = []
    for _ in range(q):
        if rng.random() < upd:
            lines.append(f'1 {rng.randint(1, n)} {rng.randint(1, hi)}')
        else:
            lines.append(f'2 {rng.randint(1, n)}')
    return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 2\n1000000000\n2 1\n2 1\n', '3 2\n5 1 5\n2 1\n2 3\n',
            case(rng, 10, 30, 10), case(rng, 300, 1000, 1000), case(rng, 2000, 2000, 1000),
            case(rng, 2000, 2000, 100), case(rng, 8000, 8000, 100),
            '200000 200000\n' + ' '.join(['1000000000'] * 200000) + '\n' + ('2 100000\n' * 200000)]
