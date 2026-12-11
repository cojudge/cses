DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` two-way roads, and every city can be reached from every other city. Answer `q` queries: given cities `a`, `b` and `c`, is there a route from `a` to `b` that never enters city `c`?

**Input**

- The first line contains `n`, `m` and `q`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`.
- Each of the next `q` lines contains three integers `a`, `b`, `c`: a query.

**Output**

For each query, print `YES` if such a route exists and `NO` otherwise.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ q ≤ 10^5
- 1 ≤ a, b, c ≤ n
- the road network is connected
'''

HINTS = ['If c is a or b the answer is NO. Otherwise removing c can only disconnect a and b if c is an articulation point lying "between" them.',
         'In a DFS tree, the child subtrees v of c with low[v] ≥ tin[c] become separate components when c is removed (everything else stays together). Find which such subtree, if any, contains a and b.']

SAMPLES = [('5 6 3\n1 2\n1 3\n2 3\n2 4\n3 4\n4 5\n1 4 2\n3 5 4\n3 5 2\n', 'YES\nNO\nYES\n')]


def graph(rng, n, extra, block=8):
    """Connected graph: a random tree with few extra edges, mostly inside small blocks -> many cut vertices."""
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = set()
    for i in range(1, n):
        a, b = perm[i], perm[rng.randrange(max(0, i - 3), i)]
        edges.add((min(a, b), max(a, b)))
    while len(edges) < n - 1 + extra:
        i = rng.randrange(n)
        j = min(n - 1, i + rng.randint(1, block))
        if i != j:
            a, b = perm[i], perm[j]
            edges.add((min(a, b), max(a, b)))
    edges = list(edges)
    rng.shuffle(edges)
    return edges


def case(rng, n, extra, q, block=8):
    edges = graph(rng, n, extra, block)
    qs = [(rng.randint(1, n), rng.randint(1, n), rng.randint(1, n)) for _ in range(q)]
    return f'{n} {len(edges)} {q}\n' + ''.join(f'{a} {b}\n' for a, b in edges) + ''.join(f'{a} {b} {c}\n' for a, b, c in qs)


def gen(rng):
    tests = ['2 1 3\n1 2\n1 2 1\n1 1 2\n2 2 2\n',
             '3 2 4\n1 2\n2 3\n1 3 2\n1 3 1\n1 2 3\n2 2 1\n']
    tests += [case(rng, 10, 3, 60), case(rng, 200, 50, 1200)]
    # path: every inner city separates its sides
    n = 1000
    tests.append(f'{n} {n - 1} 1000\n' + ''.join(f'{i} {i + 1}\n' for i in range(1, n))
                 + ''.join(f'{rng.randint(1, n)} {rng.randint(1, n)} {rng.randint(1, n)}\n' for _ in range(1000)))
    tests.append(case(rng, 10000, 8000, 60000))
    return tests
