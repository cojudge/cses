DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` one-way flights between them. City `1` is the start and city `n` is the destination; a route from `1` to `n` exists. A city is *critical* if it appears on every route (directed path) from city `1` to city `n`.

Find all critical cities.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

**Output**

First print `k`, the number of critical cities. Then print the `k` critical cities in increasing order, separated by spaces.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['A critical city dominates n in the flow graph rooted at 1 and postdominates 1 (it dominates 1 in the reversed graph rooted at n).',
         'Immediate dominators are computed in linear time by the Lengauer-Tarjan algorithm; intersect the two ancestor chains.']

SAMPLES = [('5 5\n1 2\n2 3\n2 4\n3 5\n4 5\n', '3\n1 2 5\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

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

    def diamond_chain(pairs):
        # 1 -> {2,3} -> 4 -> {5,6} -> 7 -> ... with single connectors
        edges = []
        prev = 1
        node = 2
        for _ in range(pairs):
            x, y, nxt = node, node + 1, node + 2
            node += 3
            edges.extend([(prev, x), (prev, y), (x, nxt), (y, nxt)])
            prev = nxt
        return edges

    def random_graph(n, m):
        edges = {(i, i + 1) for i in range(1, n)}
        while len(edges) < m:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a != b:
                edges.add((a, b))
        return sorted(edges)

    return [
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(5, [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5)]),
        fmt(5, [(i, i % 5 + 1) for i in range(1, 6)]),
        fmt(1000, [(i, i + 1) for i in range(1, 1000)]
            + [(i, i + 2) for i in range(1, 999)]),
        fmt(1000, random_graph(1000, 3000)),
        fmt(3001, diamond_chain(1000)),
        fmt(40000, layered(400, 100)),
    ]
