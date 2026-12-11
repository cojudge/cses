DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
A directed graph has `n` nodes and `m` edges. Answer `q` queries: can node `b` be reached from node `a` by following edges? (Every node can reach itself.)

**Input**

- The first line contains `n`, `m` and `q`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: an edge from `a` to `b`.
- Each of the next `q` lines contains two integers `a` and `b`: a query.

**Output**

For each query, print `YES` if `b` is reachable from `a`, otherwise `NO`.

**Constraints:**

- 1 ≤ n ≤ 5·10^4
- 1 ≤ m, q ≤ 10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Contract strongly connected components; inside one component everything is reachable, and the condensation is a DAG.',
         'Reachability sets as bitsets would need n² bits. Instead process the target components in blocks of 64: for each node keep one 64-bit mask, OR the masks of successors in reverse topological order, and answer the queries whose target lies in the current block.']

SAMPLES = [('4 4 3\n1 2\n2 3\n3 1\n4 3\n1 3\n1 4\n4 1\n', 'YES\nNO\nYES\n')]


def case(rng, n, m, q, cyc=0.0, span=None):
    edges = []
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    while len(edges) < m:
        i = rng.randrange(n)
        if span:
            j = rng.randint(max(0, i - 2), min(n - 1, i + span))
        else:
            j = rng.randrange(n)
        if i == j:
            continue
        if j < i and rng.random() > cyc:
            i, j = j, i  # mostly forward edges; a few backward ones create cycles
        edges.append((perm[i], perm[j]))
    qs = [(rng.randint(1, n), rng.randint(1, n)) for _ in range(q)]
    return (f'{n} {m} {q}\n' + ''.join(f'{a} {b}\n' for a, b in edges)
            + ''.join(f'{a} {b}\n' for a, b in qs))


def gen(rng):
    return ['2 1 3\n1 2\n1 2\n2 1\n2 2\n',
            case(rng, 6, 8, 20, cyc=0.2), case(rng, 50, 80, 300, cyc=0.05), case(rng, 1000, 1500, 2000, cyc=0.01, span=30),
            case(rng, 20000, 30000, 80000, cyc=0.002, span=200)]
