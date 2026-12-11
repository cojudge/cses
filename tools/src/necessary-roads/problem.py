DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
There are `n` cities and `m` roads between them, and the road network is connected: there is a route between any two cities. A road is called *necessary* if removing it disconnects some pair of cities — equivalently, the road is a bridge of the network.

Find all necessary roads.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`. There is at most one road between any pair of cities, and no road connects a city to itself.

**Output**

First print `k`, the number of necessary roads. Then print `k` lines, each with two cities `a` and `b` joined by a necessary road. The roads may be printed in any order, and each road's endpoints may be given in either order.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['A road is necessary exactly when it is a bridge: in a depth-first tree, an edge to a child subtree with no back edge to an ancestor.',
         'Lowlink values from an iterative DFS (deep graphs overflow recursion) identify those child edges.']

SAMPLES = [('5 5\n1 2\n1 4\n2 4\n3 5\n4 5\n', '2\n3 5\n4 5\n')]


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
    two_triangles = [(1, 2), (2, 3), (3, 1), (3, 4), (4, 5), (5, 6), (6, 4), (6, 7), (7, 8)]
    complete5 = [(a, b) for a in range(1, 6) for b in range(a + 1, 6)]
    long_band = ([(i, i + 1) for i in range(1, 30000)]
                 + [(i, i + 2) for i in range(1, 29999)])

    return [
        fmt(10, path),
        fmt(10, cycle),
        fmt(8, two_triangles),
        fmt(5, complete5),
        fmt(1000, random_connected(1000, 2000)),
        fmt(30000, long_band),
    ]
