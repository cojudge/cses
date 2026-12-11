DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a tree with `n` nodes numbered `1, 2, ..., n`. Every node stores a value.

Process `q` queries of two kinds:

- `1 s x`: set the value of node `s` to `x`;
- `2 a b`: report the largest value among the nodes on the path from `a` to `b` (both endpoints included).

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `v[1], v[2], ..., v[n]`: the initial values.
- Each of the next `n - 1` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`.
- Each of the last `q` lines contains a query `1 s x` or `2 a b`.

**Output**

For every query of the second kind, print the answer on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b, s ≤ n
- 1 ≤ v[i], x ≤ 10^9
'''

HINTS = [
    'Heavy-light decomposition splits any path into O(log n) contiguous ranges of a single array.',
    'Store the values in that array order in a segment tree supporting point update and range maximum.',
]

SAMPLES = [('5 3\n2 4 1 3 3\n1 2\n1 3\n2 4\n2 5\n2 3 5\n1 2 2\n2 3 5\n', '4\n3\n')]


def tree_edges(rng, n, kind='random'):
    """Edges of a tree on 1..n with shuffled labels and edge directions."""
    par = []
    for v in range(1, n):
        if kind == 'line':
            p = v - 1
        elif kind == 'star':
            p = 0
        elif kind == 'broom':          # long path, then a star at its end
            p = v - 1 if v < n // 2 else n // 2 - 1
        elif kind == 'caterpillar':    # spine with one leaf hanging off each spine node
            p = v - 2 if v % 2 == 0 and v >= 2 else max(v - 1, 0)
        elif kind == 'shallow':
            p = rng.randrange(max(0, v - 3), v)
        else:
            p = rng.randrange(v)
        par.append((p, v))
    label = list(range(1, n + 1))
    rng.shuffle(label)
    edges = []
    for p, v in par:
        a, b = label[p], label[v]
        if rng.random() < 0.5:
            a, b = b, a
        edges.append(f'{a} {b}')
    rng.shuffle(edges)
    return edges


def case(rng, n, q, kind='random', hi=10**9):
    vals = ' '.join(str(rng.randint(1, hi)) for _ in range(n))
    lines = [f'{n} {q}', vals] + tree_edges(rng, n, kind)
    for _ in range(q):
        if rng.random() < 0.4:
            lines.append(f'1 {rng.randint(1, n)} {rng.randint(1, hi)}')
        else:
            lines.append(f'2 {rng.randint(1, n)} {rng.randint(1, n)}')
    return '\n'.join(lines) + '\n'


def gen(rng):
    return [
        '1 3\n5\n2 1 1\n1 1 1000000000\n2 1 1\n',
        '2 3\n1 2\n1 2\n2 1 2\n1 2 1\n2 2 1\n',
        case(rng, 6, 20, 'star', 10),
        case(rng, 8, 30, 'line', 10),
        case(rng, 50, 200, 'random', 100),
        case(rng, 1000, 1000, 'caterpillar', 10),
        case(rng, 1500, 1500, 'broom', 10),
        case(rng, 1500, 1500, 'shallow', 10),
        case(rng, 6000, 6000, 'random', 10),
        case(rng, 100000, 100000, 'line', 10),
    ]
