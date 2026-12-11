DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are given a directed graph with weighted edges (weights may be negative). Decide whether it contains a negative cycle, that is, a cycle whose total weight is below zero, and if so show one.

**Input**

- The first line contains `n` and `m`: the number of nodes and edges. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: an edge from `a` to `b` with weight `c`.

**Output**

If there is a negative cycle, print `YES` and then, on the next line, the nodes of one such cycle in order, starting and ending with the same node. If there are several negative cycles, print any of them.

If there is no negative cycle, print `NO`.

**Constraints:**

- 1 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ a, b ≤ n
- -10^9 ≤ c ≤ 10^9
'''

HINTS = ['Run Bellman–Ford with every node starting at distance 0, so cycles anywhere are found, not only those reachable from node 1.',
         'If an edge still relaxes in round n, follow predecessor links n times to land on the cycle, then walk around it.']

SAMPLES = [('4 5\n1 2 1\n2 4 1\n3 1 1\n4 1 -3\n4 3 -2\n', 'YES\n1 2 4 1\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)


def gen(rng):
    tests = ['1 1\n1 1 -1\n', '1 1\n1 1 0\n', '2 2\n1 2 5\n2 1 -5\n', '2 2\n1 2 5\n2 1 -6\n',
             '4 3\n1 2 -1\n2 3 -1\n3 4 -1\n',                       # negative edges but acyclic
             '5 4\n1 2 1\n3 4 2\n4 5 -1\n5 3 -2\n']                  # cycle not reachable from 1
    # DAG with negative weights plus one long negative cycle far from node 1
    n, m = 2500, 5000
    edges = []
    cyc = list(range(1200, 2500))
    total = 0
    for i in range(len(cyc)):
        c = rng.randint(-10, 10)
        edges.append((cyc[i], cyc[(i + 1) % len(cyc)], c))
        total += c
    a, b, c = edges[-1]
    edges[-1] = (a, b, c - total - 1)  # cycle sum becomes exactly -1
    while len(edges) < m:
        a, b = sorted(rng.sample(range(1, 1200), 2))
        edges.append((a, b, rng.randint(-10**9, 10**9)))
    edges.sort(key=lambda e: -e[0])
    tests.append(fmt(n, edges))
    # large graph with no negative cycle: weights = potential differences + non-negative
    pot = [0] + [rng.randint(-10**8, 10**8) for _ in range(n)]
    edges = []
    for _ in range(m):
        a, b = rng.randint(1, n), rng.randint(1, n)
        edges.append((a, b, pot[b] - pot[a] + rng.randint(0, 10**8)))
    tests.append(fmt(n, edges))
    # random small graphs
    tests.append(fmt(20, [(rng.randint(1, 20), rng.randint(1, 20), rng.randint(-3, 10)) for _ in range(40)]))
    tests.append(fmt(300, [(rng.randint(1, 300), rng.randint(1, 300), rng.randint(-5, 100)) for _ in range(800)]))
    return tests
