DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a connected simple undirected graph with `n` nodes and `m` edges. A walk moves along one edge per turn; nodes and edges may be repeated.

Answer `q` queries: is there a walk that starts at node `a` and is at node `b` after exactly `x` turns?

**Input**

- The first line contains `n`, `m` and `q`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge between `a` and `b`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `q` lines contains a query `a b x`.

**Output**

For each query print `YES` or `NO` on its own line.

**Constraints:**

- 2 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ q ≤ 10^5
- 0 ≤ x ≤ 10^9
'''

HINTS = [
    'A walk of length L from a to b can be extended to length L + 2 by stepping back and forth along any edge.',
    'So only the shortest walk of each parity matters. Find them with a BFS over states (node, parity of the number of steps), once per distinct query source.',
]

SAMPLES = [('4 5 6\n1 2\n2 3\n1 3\n2 4\n3 4\n1 2 2\n1 4 1\n1 4 5\n2 2 1\n2 2 2\n3 4 8\n',
            'YES\nNO\nYES\nNO\nYES\nYES\n')]


def graph(rng, n, m, bipartite=False):
    """Random connected simple graph; if bipartite, edges only join different colours (colour = node parity)."""
    edges = set()
    order = list(range(1, n + 1))
    rng.shuffle(order)
    for i in range(1, n):
        u = order[i]
        while True:
            v = order[rng.randrange(i)]
            if not bipartite or (u + v) % 2 == 1:
                break
            # pick a valid earlier node of the other colour if one exists
            cands = [w for w in order[:i] if (u + w) % 2 == 1]
            if cands:
                v = rng.choice(cands)
                break
            v = None
            break
        if v is None:
            return None
        edges.add((min(u, v), max(u, v)))
    tries = 0
    while len(edges) < m and tries < 50 * m:
        tries += 1
        u, v = rng.randint(1, n), rng.randint(1, n)
        if u == v or (bipartite and (u + v) % 2 == 0):
            continue
        edges.add((min(u, v), max(u, v)))
    return list(edges)


def case(rng, n, m, q, bipartite=False, xmax=10**9, sources=None):
    edges = None
    while edges is None:
        edges = graph(rng, n, m, bipartite)
    lines = [f'{n} {len(edges)} {q}'] + [f'{a} {b}' for a, b in edges]
    for i in range(q):
        a = rng.randint(1, n) if sources is None else sources[i % len(sources)]
        x = rng.choice([0, 1, 2, rng.randint(0, 20), rng.randint(0, xmax)])
        lines.append(f'{a} {rng.randint(1, n)} {x}')
    return '\n'.join(lines) + '\n'


def gen(rng):
    path = '5 4 6\n1 2\n2 3\n3 4\n4 5\n1 5 4\n1 5 3\n1 5 1000000000\n3 3 0\n3 3 1\n2 4 999999999\n'
    tri = '3 3 4\n1 2\n2 3\n1 3\n1 1 1\n1 1 2\n1 1 3\n2 3 0\n'
    return [
        '2 1 4\n1 2\n1 2 0\n1 2 1\n2 2 2\n1 1 1000000000\n', path, tri,
        case(rng, 8, 10, 50, False, 12), case(rng, 10, 12, 50, True, 12),
        case(rng, 300, 600, 1000, False, 600), case(rng, 1000, 999, 1500, True),   # a tree
        case(rng, 2500, 5000, 100000, False, 10**9, list(range(1, 2501))),
    ]
