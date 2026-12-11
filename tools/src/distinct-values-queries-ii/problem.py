DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers. Process `q` queries of two kinds:

- `1 k u`: set the value at position `k` to `u`;
- `2 a b`: check whether all values in the subarray `x[a..b]` are distinct.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains a query `1 k u` or `2 a b`.

**Output**

For each query of the second kind, print `YES` if all values in the range are distinct and `NO` otherwise.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Let prev[i] be the previous position holding the same value. The range [a, b] is all distinct iff max(prev[a..b]) < a.',
         'Keep the positions of every value in a sorted set; an update changes prev for at most three positions, kept in a max segment tree.']

SAMPLES = [('5 4\n3 2 7 2 8\n2 3 5\n2 2 5\n1 2 9\n2 2 5\n', 'YES\nNO\nYES\n')]


def case(rng, n, q, v, short=None):
    x = [rng.randint(1, v) for _ in range(n)]
    lines = []
    for _ in range(q):
        if rng.random() < 0.4:
            lines.append(f'1 {rng.randint(1, n)} {rng.randint(1, v)}')
        else:
            a = rng.randint(1, n)
            b = rng.randint(a, min(n, a + short)) if short else rng.randint(a, n)
            lines.append(f'2 {a} {b}')
    return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 3\n5\n2 1 1\n1 1 5\n2 1 1\n', '3 5\n1 1 1\n2 1 3\n1 2 2\n2 1 2\n1 3 3\n2 1 3\n',
            case(rng, 10, 40, 6), case(rng, 1000, 1000, 1000, short=60), case(rng, 2000, 1500, 1000),
            case(rng, 2000, 2000, 300, short=60),
            case(rng, 6000, 6000, 100, short=300),
            '200000 200000\n' + ' '.join(str(i) for i in range(1, 200001)) + '\n' + ('2 1 200000\n' * 200000)]
