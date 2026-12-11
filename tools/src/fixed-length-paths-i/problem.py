DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a tree with `n` nodes. Count the paths in the tree that consist of exactly `k` edges. A path is determined by its two (distinct) endpoints, so a path and its reverse are the same path.

**Input**

- The first line contains `n` and `k`.
- Each of the next `n - 1` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`. The nodes are numbered `1, 2, ..., n`.

**Output**

The number of paths with exactly `k` edges.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = [
    'Pick a centroid and count only the paths that pass through it, then remove it and recurse on the remaining parts.',
    'For each subtree of the centroid, combine its depth counts with the counts of the subtrees already processed: a node at depth d pairs with earlier nodes at depth k - d.',
]

SAMPLES = [('5 2\n1 2\n2 3\n3 4\n3 5\n', '4\n')]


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


def case(rng, n, k, kind='random'):
    return '\n'.join([f'{n} {k}'] + tree_edges(rng, n, kind)) + '\n'


def gen(rng):
    return [
        '1 1\n', '2 1\n1 2\n', '2 2\n2 1\n',
        case(rng, 7, 3, 'star'), case(rng, 7, 2, 'star'),
        case(rng, 10, 4, 'line'), case(rng, 60, 5, 'random'),
        case(rng, 3000, 40, 'caterpillar'), case(rng, 2000, 1000, 'broom'),
        case(rng, 2000, 30, 'shallow'),
        case(rng, 6000, 12, 'random'),
        case(rng, 12000, 6000, 'line'),
    ]
