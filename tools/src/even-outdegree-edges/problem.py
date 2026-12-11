DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are given an undirected simple graph with `n` nodes and `m` edges. Choose a direction for every edge so that in the resulting directed graph every node has an even outdegree (the number of edges leaving the node is even; zero counts as even).

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: an undirected edge between nodes `a` and `b`. The graph is simple (at most one edge between any pair of nodes).

**Output**

Print `m` lines describing the directions of the edges. Each line has two integers `a b` meaning the edge is directed from `a` to `b`. Every given edge must appear exactly once, in one direction or the other. Any valid orientation may be printed.

If no such orientation exists, print only `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['A component can work only when it has an even number of edges, since outdegrees in a component sum to its edge count.',
         'Orient back edges up the DFS tree, then decide each tree edge at its child\'s finish so the child\'s outdegree parity becomes even.']

SAMPLES = [('4 4\n1 2\n2 3\n3 4\n1 4\n', '1 2\n3 2\n3 4\n1 4\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def ring(n):
        return [(i, i + 1) for i in range(1, n)] + [(n, 1)]

    def random_graph(n, m):
        edges = set()
        while len(edges) < m:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a != b:
                edges.add((min(a, b), max(a, b)))
        return sorted(edges)

    two_squares = ring(4) + [(a + 4, b + 4) for a, b in ring(4)]
    square_plus_triangle = ring(4) + [(5, 6), (6, 7), (7, 5)]

    return [
        fmt(2, [(1, 2)]),
        fmt(3, [(1, 2), (2, 3)]),
        fmt(3, [(1, 2), (2, 3), (3, 1)]),
        fmt(5, ring(4)),
        fmt(8, two_squares),
        fmt(7, square_plus_triangle),
        fmt(800, random_graph(800, 2500)),
        fmt(10000, ring(10000) + [((i - 1) % 10000 + 1, (i + 1) % 10000 + 1) for i in range(1, 10001)]),
    ]
