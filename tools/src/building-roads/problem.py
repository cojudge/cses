DIFFICULTY = 'Easy'
COMPARE = 'checker'

STATEMENT = '''
A country has `n` cities joined by `m` two-way roads. You want to add new roads so that every city can be reached from every other city.

Find the minimum number of new roads and list one possible set of them.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`.

No road connects a city to itself, and there is at most one road between any pair of cities.

**Output**

First print `k`, the minimum number of roads to build. Then print `k` lines, each with two cities `a` and `b` that a new road joins. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Find the connected components. With c components you need exactly c − 1 new roads.',
         'Pick one city from each component and join consecutive representatives.']

SAMPLES = [('4 2\n1 2\n3 4\n', '1\n2 3\n')]


def graph(rng, n, m, comps=None):
    """Random simple graph with m edges; if comps is given, edges stay inside comps groups."""
    label = [rng.randrange(comps) if comps else 0 for _ in range(n)]
    groups = {}
    for v in range(n):
        groups.setdefault(label[v], []).append(v + 1)
    big = [g for g in groups.values() if len(g) >= 2]
    edges = set()
    while len(edges) < m:
        g = rng.choice(big)
        a, b = rng.sample(g, 2)
        if (a, b) not in edges and (b, a) not in edges:
            edges.add((a, b))
    return f'{n} {m}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def gen(rng):
    return [
        '2 1\n1 2\n',
        '3 1\n2 3\n',
        '5 1\n4 5\n',
        graph(rng, 10, 8, 4),
        graph(rng, 1000, 1500, 30),
        graph(rng, 70000, 65000, 2000),
        graph(rng, 3000, 1),
    ]
