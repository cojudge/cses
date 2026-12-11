DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
There are `n` cities and `m` existing one-way flights between them. You may add new one-way flights between any pairs of distinct cities. Add the minimum possible number of new flights so that the resulting network is strongly connected: from every city you can reach every other city following flight directions.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: an existing flight from city `a` to city `b`.

**Output**

First print `k`, the minimum number of new flights. Then print `k` lines, each with two integers `a b` describing a new flight from `a` to `b`. Any valid minimum solution may be printed.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Contract strongly connected components. With p source components and q sink components in the condensation DAG, at least max(p, q) flights are necessary (and sufficient).',
         'Match source components to reachable sink components (a flow in the condensation DAG), cycle the matched sinks to the next matched sources, and handle the unmatched remainder cyclically.']

SAMPLES = [('4 5\n1 2\n2 3\n3 1\n1 4\n3 4\n', '1\n4 2\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def random_dag(n, m):
        order = list(range(1, n + 1))
        rng.shuffle(order)
        edges = set()
        while len(edges) < m:
            i = rng.randint(0, n - 2)
            j = rng.randint(i + 1, n - 1)
            edges.add((order[i], order[j]))
        return sorted(edges)

    def layered(layers, width):
        def node(layer, idx):
            return layer * width + idx + 1

        edges = []
        for layer in range(layers - 1):
            for idx in range(width):
                edges.append((node(layer, idx), node(layer + 1, idx)))
                if idx + 1 < width:
                    edges.append((node(layer, idx), node(layer + 1, idx + 1)))
        return edges

    return [
        fmt(1, [(1, 1)]),
        fmt(5, [(1, 1)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(4, [(1, 2), (1, 3), (2, 4), (3, 4)]),
        fmt(6, [(1, 2), (2, 3), (4, 5), (5, 6)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)] + [(10, 1)]),
        fmt(1000, random_dag(1000, 3000)),
        fmt(6000, random_dag(6000, 15000)),
        fmt(15000, layered(150, 100)),
    ]
