DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
A forest is drawn on an `n × n` grid; each cell is either empty (`.`) or holds a tree (`*`). Process `q` queries of two kinds:

- `1 y x`: toggle the cell in row `y`, column `x` (a tree is cut down, or a tree is planted on an empty cell);
- `2 y1 x1 y2 x2`: count the trees in the rectangle with opposite corners `(y1, x1)` and `(y2, x2)`.

**Input**

- The first line contains `n` and `q`.
- Then `n` lines follow, each with `n` characters `.` or `*`.
- Each of the next `q` lines contains a query `1 y x` or `2 y1 x1 y2 x2`.

**Output**

For each query of the second kind, print the number of trees.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ q ≤ 2·10^5
- 1 ≤ y, x ≤ n
- 1 ≤ y1 ≤ y2 ≤ n, 1 ≤ x1 ≤ x2 ≤ n
'''

HINTS = ['Use a two-dimensional Fenwick tree: both a toggle and a prefix-rectangle count take O(log² n).',
         'A rectangle count is four prefix counts combined by inclusion–exclusion.']

SAMPLES = [('4 3\n.*..\n*.**\n**..\n****\n2 2 2 3 4\n1 3 3\n2 2 2 3 4\n', '3\n4\n')]


def case(rng, n, q, p):
    rows = [''.join('*' if rng.random() < p else '.' for _ in range(n)) for _ in range(n)]
    lines = []
    for _ in range(q):
        if rng.random() < 0.4:
            lines.append(f'1 {rng.randint(1, n)} {rng.randint(1, n)}')
        else:
            y1, y2 = sorted((rng.randint(1, n), rng.randint(1, n)))
            x1, x2 = sorted((rng.randint(1, n), rng.randint(1, n)))
            lines.append(f'2 {y1} {x1} {y2} {x2}')
    return f'{n} {q}\n' + '\n'.join(rows) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 4\n.\n2 1 1 1 1\n1 1 1\n2 1 1 1 1\n1 1 1\n',
            case(rng, 5, 30, 0.5), case(rng, 30, 300, 0.3), case(rng, 100, 1000, 0.9),
            case(rng, 300, 2000, 0.5), case(rng, 300, 8000, 0.5),
            '1000 200000\n' + ('.' * 1000 + '\n') * 1000 + ('2 1 1 1000 1000\n' * 100000) + ('1 500 500\n' * 100000)]
