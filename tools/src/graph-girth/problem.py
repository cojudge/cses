DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an undirected graph with `n` nodes and `m` edges. Determine its *girth*: the length of the shortest cycle in the graph. If the graph has no cycles, print `-1`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: an undirected edge between nodes `a` and `b`. There is at most one edge between any pair of nodes.

**Output**

Print one integer: the girth of the graph, or `-1` if there are no cycles.

**Constraints:**

- 1 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ a, b ≤ n
'''

HINTS = ['For each edge (u, v), the shortest cycle using it is the shortest u-v path avoiding that edge, plus one.',
         'Run a BFS from u without the edge for every edge; n and m are small enough for this O(m·(n+m)) approach, and prune once BFS depth reaches the best answer so far.']

SAMPLES = [('5 6\n1 2\n1 3\n2 4\n2 5\n3 4\n4 5\n', '3\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def random_graph(n, m):
        edges = set()
        while len(edges) < m:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a != b:
                edges.add((min(a, b), max(a, b)))
        return sorted(edges)

    def grid(rows, cols):
        def node(r, c):
            return r * cols + c + 1

        edges = []
        for r in range(rows):
            for c in range(cols):
                if c + 1 < cols:
                    edges.append((node(r, c), node(r, c + 1)))
                if r + 1 < rows:
                    edges.append((node(r, c), node(r + 1, c)))
        return edges

    max_edges = [(rng.randint(1, i - 1), i) for i in range(2, 2501)]
    seen = {(min(a, b), max(a, b)) for a, b in max_edges}
    while len(max_edges) < 5000:
        a = rng.randint(1, 2500)
        b = rng.randint(1, 2500)
        if a == b:
            continue
        key = (min(a, b), max(a, b))
        if key not in seen:
            seen.add(key)
            max_edges.append(key)

    return [
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)] + [(10, 1)]),
        fmt(5, [(1, 2), (2, 3), (3, 1), (3, 4), (4, 5)]),
        fmt(6, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4)]),
        fmt(25, grid(5, 5)),
        fmt(2500, max_edges),
    ]
