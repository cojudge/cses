DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a connected undirected weighted graph with `n` nodes and `m` edges, numbered `1, ..., m` in input order. Then `q` edge sets are given. For each set, determine whether all of its edges can be included simultaneously in a minimum spanning tree (MST) of the graph.

**Input**

- The first line contains `n`, `m` and `q`.
- Each of the next `m` lines contains three integers `a b w`: an edge between nodes `a` and `b` with weight `w`. The graph is connected and simple.
- Then, for each of the `q` sets: a line with its size, followed by a line containing its edge numbers (the line may be empty for a set of size 0). The total number of edges over all sets is at most `m`.

**Output**

For each set, print `YES` if all of its edges can be included in a minimum spanning tree, otherwise print `NO`, each on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ w ≤ 10^9
'''

HINTS = ['Fix any MST (Kruskal). A set is feasible only if it is acyclic and every non-tree edge in it has weight equal to the maximum edge weight on its tree path.',
         'Simultaneously, those non-tree edges must be matched injectively to distinct droppable tree edges of equal weight on their paths, none of which may belong to the set.']

SAMPLES = [('5 6 4\n1 2 4\n1 3 2\n2 4 2\n3 4 1\n3 5 3\n4 5 3\n3\n2 3 4\n1\n1\n2\n2 6\n2\n5 6\n', 'YES\nNO\nYES\nNO\n')]


def gen(rng):
    def fmt(n, edges, sets):
        out = [f'{n} {len(edges)} {len(sets)}']
        out.extend(f'{a} {b} {w}' for a, b, w in edges)
        for s in sets:
            out.append(str(len(s)))
            out.append(' '.join(map(str, s)))
        return '\n'.join(out) + '\n'

    def random_connected(n, m, max_w):
        edges = []
        seen = set()
        for v in range(2, n + 1):
            u = rng.randint(1, v - 1)
            edges.append((u, v, rng.randint(1, max_w)))
            seen.add((u, v))
        while len(edges) < m:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a == b:
                continue
            key = (min(a, b), max(a, b))
            if key in seen:
                continue
            seen.add(key)
            edges.append((key[0], key[1], rng.randint(1, max_w)))
        rng.shuffle(edges)
        return edges

    sample_edges = [(1, 2, 4), (1, 3, 2), (2, 4, 2), (3, 4, 1), (3, 5, 3), (4, 5, 3)]
    sample_sets = [[2, 3, 4], [1]]

    triangle = [(1, 2, 1), (2, 3, 1), (1, 3, 1)]
    triangle_sets = [[1, 2, 3], []]

    heavy_triangle = [(1, 2, 1), (2, 3, 2), (1, 3, 100)]
    heavy_sets = [[3], [1, 2]]

    path_edges = [(i, i + 1, rng.randint(1, 1000)) for i in range(1, 1000)]
    path_sets = [list(range(1, 1000))]

    big_edges = random_connected(20000, 60000, 1000)
    big_sets = []
    for _ in range(8000):
        size = rng.randint(0, 10)
        big_sets.append(rng.sample(range(1, 60001), size) if size else [])
    big_sets.append(rng.sample(range(1, 60001), 1000))

    return [
        fmt(5, sample_edges, sample_sets),
        fmt(3, triangle, triangle_sets),
        fmt(3, heavy_triangle, heavy_sets),
        fmt(1000, path_edges, path_sets),
        fmt(1000, random_connected(1000, 2000, 3),
            [rng.sample(range(1, 2001), rng.randint(0, 20)) for _ in range(200)]),
        fmt(20000, big_edges, big_sets),
    ]
