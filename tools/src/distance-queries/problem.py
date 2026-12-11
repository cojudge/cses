DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a tree with `n` nodes, numbered `1, 2, ..., n`. The distance between two nodes is the number of edges on the unique path connecting them.

Answer `q` questions, each asking for the distance between two given nodes.

**Input**

- The first line contains `n` and `q`.
- Then there are `n - 1` lines, each with two integers `a` and `b` meaning there is an edge between nodes `a` and `b`.
- Finally, there are `q` lines, each with two integers `a` and `b`: the nodes whose distance is asked.

**Output**

For each question, print the distance between the two nodes on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Root the tree anywhere and precompute depths plus binary lifting ancestors; the distance is depth[a] + depth[b] - 2 * depth[lca].']

SAMPLES = [('5 3\n1 2\n1 3\n3 4\n3 5\n1 3\n2 5\n1 4\n', '1\n3\n2\n')]


def gen(rng):
    def fmt(n, edges, queries):
        return (f'{n} {len(queries)}\n'
                + ''.join(f'{a} {b}\n' for a, b in edges)
                + ''.join(f'{a} {b}\n' for a, b in queries))

    def line(n):
        return [(i, i + 1) for i in range(1, n)]

    def star(n):
        return [(1, i) for i in range(2, n + 1)]

    def balanced(n):
        return [(i // 2, i) for i in range(2, n + 1)]

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    def random_queries(n, q):
        return [(rng.randint(1, n), rng.randint(1, n)) for _ in range(q)]

    big_queries = [(1, 100000), (100000, 1), (1, 100000), (100000, 1)] * 25000

    return [
        fmt(1, [], [(1, 1), (1, 1)]),
        fmt(2, [(1, 2)], [(1, 2), (2, 1), (1, 1)]),
        fmt(6, star(6), [(2, 3), (1, 6), (4, 4)]),
        fmt(6, line(6), [(1, 6), (2, 5), (3, 3), (6, 1)]),
        fmt(31, balanced(31), [(8, 9), (16, 31), (1, 31), (12, 13)]),
        fmt(1000, random_tree(1000), random_queries(1000, 1000)),
        fmt(6000, random_tree(6000), random_queries(6000, 6000)),
        fmt(100000, line(100000), big_queries),
    ]
