DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a connected undirected weighted graph with `n` nodes and `m` edges. For each edge, determine whether it can belong to *some* minimum spanning tree (MST) of the graph — not necessarily the one a particular algorithm picks when there are ties.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains three integers `a b w`: an edge between nodes `a` and `b` with weight `w`. The graph is connected and simple.

**Output**

For each edge in input order, print `YES` if the edge can be included in a minimum spanning tree, otherwise print `NO`. Each answer on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ w ≤ 10^9
'''

HINTS = ['Compute any MST with Kruskal\'s algorithm; every MST edge trivially qualifies.',
         'A non-tree edge qualifies exactly when its weight equals the maximum edge weight on the tree path between its endpoints (binary lifting answers path-maximum queries).']

SAMPLES = [('5 6\n1 2 4\n1 3 2\n2 4 2\n3 4 1\n3 5 3\n4 5 3\n', 'NO\nYES\nYES\nYES\nYES\nYES\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {w}\n' for a, b, w in edges)

    def random_connected(n, m, max_w):
        edges = set()
        tree = []
        for v in range(2, n + 1):
            u = rng.randint(1, v - 1)
            w = rng.randint(1, max_w)
            tree.append((u, v, w))
            edges.add((u, v))
        extra = []
        while len(extra) < m - (n - 1):
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a == b:
                continue
            key = (min(a, b), max(a, b))
            if key in edges:
                continue
            edges.add(key)
            extra.append((key[0], key[1], rng.randint(1, max_w)))
        all_edges = tree + extra
        rng.shuffle(all_edges)
        return all_edges

    max_edges = [(i, i + 1, rng.randint(1, 1000)) for i in range(1, 30000)]
    seen = {(a, b) for a, b, _ in max_edges}
    while len(max_edges) < 60000:
        a = rng.randint(1, 30000)
        b = rng.randint(1, 30000)
        if a == b:
            continue
        key = (min(a, b), max(a, b))
        if key in seen:
            continue
        seen.add(key)
        max_edges.append((key[0], key[1], rng.randint(1, 1000)))

    return [
        fmt(2, [(1, 2, 5)]),
        fmt(3, [(1, 2, 1), (2, 3, 1), (1, 3, 1)]),
        fmt(3, [(1, 2, 1), (2, 3, 2), (1, 3, 100)]),
        fmt(4, [(1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 1, 1), (1, 3, 1)]),
        fmt(10, [(i, i + 1, rng.randint(1, 1000000000)) for i in range(1, 10)]),
        fmt(1000, random_connected(1000, 3000, 3)),
        fmt(30000, max_edges),
    ]
