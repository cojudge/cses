DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a connected undirected weighted graph with `n` nodes and `m` edges. For each edge, compute the cost of a minimum spanning tree that is forced to include that edge.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains three integers `a b w`: an edge between nodes `a` and `b` with weight `w`. The graph is connected and simple.

**Output**

For each edge in input order, print the minimum spanning tree cost when that edge must be included, each on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ w ≤ 10^9
'''

HINTS = ['Fix one MST and its total weight W. For an edge already in the MST the answer is W.',
         'Forcing a non-tree edge creates one cycle; drop its maximum-weight edge, giving W + w - (path maximum), answered with binary lifting.']

SAMPLES = [('5 6\n1 2 4\n1 3 2\n2 4 2\n3 4 1\n3 5 4\n4 5 3\n', '10\n8\n8\n8\n9\n8\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {w}\n' for a, b, w in edges)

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

    return [
        fmt(2, [(1, 2, 5)]),
        fmt(3, [(1, 2, 1), (2, 3, 1), (1, 3, 1)]),
        fmt(3, [(1, 2, 1), (2, 3, 2), (1, 3, 100)]),
        fmt(10, [(i, i + 1, rng.randint(1, 1000000000)) for i in range(1, 10)]),
        fmt(1000, random_connected(1000, 3000, 3)),
        fmt(10000, random_connected(10000, 18000, 1000)),
    ]
