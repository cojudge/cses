DIFFICULTY = 'Easy'
COMPARE = 'checker'

STATEMENT = '''
You are given an undirected graph with `n` nodes and `m` edges. Choose a direction for every edge so that the resulting directed graph is acyclic (it contains no directed cycle).

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: an undirected edge between nodes `a` and `b`.

**Output**

Print `m` lines, each with two integers `a b` meaning the edge is directed from `a` to `b`. Every given edge must appear exactly once (in one direction or the other), and the resulting directed graph must be acyclic. Any valid orientation may be printed.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Fix any ordering of the vertices and orient every edge from the earlier vertex to the later one.',
         'Along any directed path the ordering strictly increases, so a directed cycle is impossible.']

SAMPLES = [('3 3\n1 2\n2 3\n3 1\n', '1 2\n2 3\n3 2\n')]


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

    cycle = [(i, i + 1) for i in range(1, 10)] + [(10, 1)]

    return [
        fmt(2, [(1, 2)]),
        fmt(10, cycle),
        fmt(7, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4)]),
        fmt(5, [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]),
        fmt(800, random_graph(800, 2500)),
        fmt(80000, [(i, i + 1) for i in range(1, 80000)] + [(1, i) for i in range(3, 80001)]),
    ]
