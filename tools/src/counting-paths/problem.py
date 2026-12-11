DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a tree with `n` nodes, and `m` paths in the tree. Each path is specified by its two endpoints, and consists of every node on the unique route between them.

For each node, count how many of the `m` paths pass through that node. Every node on the route between the endpoints counts, endpoints included.

**Input**

- The first line contains `n` and `m`. The nodes are numbered `1, 2, ..., n`.
- Then there are `n - 1` lines describing the edges, each with two integers `a` and `b`: an edge between nodes `a` and `b`.
- Finally, there are `m` lines, each with two integers `a` and `b`: a path whose endpoints are `a` and `b`.

**Output**

Print `n` integers, separated by spaces: for each node `1, 2, ..., n` in order, the number of paths containing that node.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Root the tree and use difference counts: mark the two endpoints of each path and subtract a correction at their lowest common ancestor, then accumulate subtree sums bottom-up.',
         'Binary lifting finds lowest common ancestors quickly, even on a long chain-shaped tree.']

SAMPLES = [('5 3\n1 2\n1 3\n3 4\n3 5\n1 3\n2 5\n1 4\n', '3 1 3 1 1\n')]


def gen(rng):
    def fmt(n, edges, paths):
        return (f'{n} {len(paths)}\n'
                + ''.join(f'{a} {b}\n' for a, b in edges)
                + ''.join(f'{a} {b}\n' for a, b in paths))

    def chain(n):
        return [(i, i + 1) for i in range(1, n)]

    def star(n):
        return [(1, i) for i in range(2, n + 1)]

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    def random_paths(n, m):
        return [(rng.randint(1, n), rng.randint(1, n)) for _ in range(m)]

    max_paths = [(1, 100000)] * 100000

    return [
        fmt(1, [], [(1, 1), (1, 1), (1, 1)]),
        fmt(6, chain(6), [(1, 6), (6, 6), (2, 4), (1, 1)]),
        fmt(8, star(8), [(2, 3), (4, 5), (1, 8), (8, 8)]),
        fmt(1000, random_tree(1000), random_paths(1000, 1000)),
        fmt(8000, random_tree(8000), random_paths(8000, 6000)),
        fmt(100000, chain(100000), max_paths),
    ]
