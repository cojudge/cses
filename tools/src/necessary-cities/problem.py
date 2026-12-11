DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
There are `n` cities and `m` roads between them, and the road network is connected: there is a route between any two cities. A city is called *necessary* if removing that city (and its roads) disconnects some pair of other cities — equivalently, the city is a cut vertex (articulation point) of the network.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`. There is at most one road between any pair of cities, and no road connects a city to itself.

**Output**

First print `k`, the number of necessary cities. Then print the `k` necessary cities separated by spaces. They may be printed in any order.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['In a depth-first tree, a non-root vertex u is a cut vertex when some child subtree has no back edge to a strict ancestor of u (lowlink of the child at least tin[u]).',
         'The root is a cut vertex exactly when it has more than one child in the DFS tree; run the search iteratively for deep graphs.']

SAMPLES = [('5 5\n1 2\n1 4\n2 4\n3 5\n4 5\n', '2\n4 5\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def random_connected(n, extra):
        edges = []
        seen = set()
        for v in range(2, n + 1):
            u = rng.randint(1, v - 1)
            edges.append((u, v))
            seen.add((u, v))
        while len(edges) < (n - 1) + extra:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a == b:
                continue
            key = (min(a, b), max(a, b))
            if key in seen:
                continue
            seen.add(key)
            edges.append(key)
        return edges

    path = [(i, i + 1) for i in range(1, 10)]
    cycle = [(i, i + 1) for i in range(1, 10)] + [(10, 1)]
    star = [(1, i) for i in range(2, 11)]
    two_triangles = [(1, 2), (2, 3), (3, 1), (3, 4), (4, 5), (5, 6), (6, 4), (6, 7), (7, 8)]
    complete5 = [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]
    long_band = ([(i, i + 1) for i in range(1, 30000)]
                 + [(i, i + 2) for i in range(1, 29999)])

    return [
        fmt(10, path),
        fmt(10, cycle),
        fmt(10, star),
        fmt(8, two_triangles),
        fmt(5, complete5),
        fmt(1000, random_connected(1000, 2000)),
        fmt(30000, long_band),
    ]
