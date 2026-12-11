DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a tree with `n` nodes, some of which contain a coin (at least one coin exists). For a query `(a, b)`, consider all paths that start at `a`, end at `b`, and visit at least one coin node (the path may revisit nodes and may be longer than the direct `a`-`b` route). Find the minimum possible length (number of edges) of such a path.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `c1, ..., cn`: `ci = 1` if node `i` has a coin, else `0`.
- Then there are `n - 1` lines describing the edges of the tree.
- Finally, there are `q` lines, each with two integers `a` and `b`.

**Output**

For each query, print the minimum length of an `a`-to-`b` path that visits a coin node.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['A detour to the nearest coin off the a-b path costs twice its distance from the path; or the path may pass through a coin on the a-b route itself.',
         'Precompute nearest-coin distances down (in subtree) and up (outside), plus binary lifting storing chain minima of detour values for LCA queries.']

SAMPLES = [('5 4\n1 0 0 1 0\n2 4\n2 3\n1 3\n3 5\n1 5\n3 2\n4 4\n5 5\n', '2\n3\n0\n4\n')]


def gen(rng):
    def fmt(n, coins, edges, queries):
        return (f'{n} {len(queries)}\n'
                + ' '.join(map(str, coins)) + '\n'
                + ''.join(f'{a} {b}\n' for a, b in edges)
                + ''.join(f'{a} {b}\n' for a, b in queries))

    def random_queries(n, count):
        return [(rng.randint(1, n), rng.randint(1, n)) for _ in range(count)]

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    return [
        fmt(1, [1], [], [(1, 1), (1, 1)]),
        fmt(10, [1] + [0] * 9, [(i, i + 1) for i in range(1, 10)],
            [(10, 10), (10, 5), (3, 7)]),
        fmt(10, [0] * 9 + [1], [(i, i + 1) for i in range(1, 10)],
            [(1, 2), (1, 10), (5, 5)]),
        fmt(1000, [rng.randint(0, 1) for _ in range(999)] + [1],
            random_tree(1000), random_queries(1000, 1000)),
        fmt(15000, [rng.randint(0, 1) for _ in range(14999)] + [1],
            [(i, i + 1) for i in range(1, 15000)], random_queries(15000, 15000)),
    ]
