DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given an undirected graph with `n` nodes and `m` edges. A *subgraph* keeps all nodes of the original graph and chooses a subset of its edges. A subgraph is *Eulerian* when every node has even degree inside it (isolated nodes, with degree 0, are fine).

Count the Eulerian subgraphs, modulo `1000000007`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`. There is at most one edge between any two nodes, and no edge connects a node to itself.

**Output**

Print the number of Eulerian subgraphs modulo `1000000007`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Choosing edges with all even degrees is the cycle space of the graph.',
         'Its dimension is m - n + (number of connected components), so the count is a power of two.']

SAMPLES = [('4 3\n1 2\n1 3\n2 3\n', '2\n')]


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

    return [
        fmt(1, []),
        fmt(4, []),
        fmt(2, [(1, 2)]),
        fmt(4, [(1, 2), (2, 3), (3, 4), (4, 1)]),
        fmt(7, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(5, [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]),
        fmt(600, random_graph(600, 2500)),
        fmt(40000, random_graph(40000, 80000)),
    ]
