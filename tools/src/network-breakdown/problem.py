DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A network has `n` computers and `m` undirected connections between them. Connections break down one after another and are never repaired; each breakdown line refers to a connection that is still present. After every breakdown, calculate how many connected components the network has.

**Input**

- The first line contains `n`, `m` and `k`: the number of computers, connections and breakdowns.
- Then there are `m` lines describing the connections.
- Finally, there are `k` lines describing the breakdowns, each naming the two computers of the connection that breaks.

**Output**

After each breakdown, print the number of connected components, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ k ≤ m
- 1 ≤ a, b ≤ n
'''

HINTS = ['Process the breakdowns backwards: start from the graph after all breakdowns and add connections back with a DSU.',
         'Removing an edge can only be simulated in reverse as a union, which maintains the component count.']

SAMPLES = [('5 5 3\n1 2\n1 3\n2 3\n3 4\n4 5\n3 4\n2 3\n4 5\n', '2 2 3\n')]


def gen(rng):
    def fmt(n, edges, breaks):
        return (f'{n} {len(edges)} {len(breaks)}\n'
                + ''.join(f'{a} {b}\n' for a, b in edges)
                + ''.join(f'{a} {b}\n' for a, b in breaks))

    def random_graph(n, m):
        edges = set()
        while len(edges) < m:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a != b:
                edges.add((min(a, b), max(a, b)))
        return sorted(edges)

    path = [(i, i + 1) for i in range(1, 10)]
    band = ([(i, i + 1) for i in range(1, 20000)]
            + [(i, i + 2) for i in range(1, 19999)]
            + [(1, 4), (2, 5), (3, 6)])

    edges1000 = random_graph(1000, 3000)
    return [
        fmt(2, [(1, 2)], [(1, 2)]),
        fmt(5, [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)],
            [(1, 3), (2, 3), (1, 2)]),
        fmt(10, path, [(int(a), int(b)) for a, b in reversed(path[:5])]),
        fmt(1000, edges1000, rng.sample(edges1000, 1000)),
        fmt(20000, band, rng.sample(band, len(band))),
    ]
