DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are given an undirected simple graph with `n` nodes and `m` edges. Choose a direction for every edge so that the resulting directed graph is strongly connected: for every pair of vertices there is a directed path between them.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: an undirected edge between nodes `a` and `b`. The graph is simple (at most one edge between any pair of nodes).

**Output**

Print `m` lines describing the directions of the edges. Each line has two integers `a b` meaning the edge is directed from `a` to `b`. Every given edge must appear exactly once, in one direction or the other. Any valid orientation may be printed.

If no strongly connected orientation exists, print only `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['A strongly connected orientation exists exactly when the graph is connected and bridgeless (Robbins\' theorem).',
         'Orient DFS tree edges away from the root and back edges toward their ancestor; a bridge in the DFS tree makes this impossible.']

SAMPLES = [('3 3\n1 2\n1 3\n2 3\n', '1 2\n2 3\n3 1\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def ring(n):
        return [(i, i + 1) for i in range(1, n)] + [(n, 1)]

    def ring_with_chords(n, chord_count):
        edges = set(ring(n))
        while len(edges) < n + chord_count:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a != b:
                edges.add((min(a, b), max(a, b)))
        return sorted(edges)

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    return [
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(10, ring(10)),
        fmt(6, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4)]),
        fmt(5, [(1, 2), (2, 3), (3, 1), (1, 4), (4, 5), (5, 1)]),
        fmt(5, [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]),
        fmt(100, random_tree(100)),
        fmt(800, ring_with_chords(800, 2000)),
        fmt(8000, ring(8000) + [((i - 1) % 8000 + 1, (i + 1) % 8000 + 1) for i in range(1, 8001)]),
    ]
