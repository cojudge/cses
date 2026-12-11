DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a tree with `n` nodes, numbered `1, 2, ..., n`.

A *matching* is a set of edges in which no node is an endpoint of more than one chosen edge. Find a matching with as many edges as possible, and report how many edges it contains.

**Input**

- The first line contains `n`.
- Then there are `n - 1` lines, each with two integers `a` and `b` meaning there is an edge between nodes `a` and `b`.

**Output**

One integer: the maximum possible number of edges in a matching.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Root the tree arbitrarily and decide bottom-up: an unmatched node should be matched to one of its still unmatched children if possible.']

SAMPLES = [('5\n1 2\n1 3\n3 4\n3 5\n', '2\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def line(n):
        return [(i, i + 1) for i in range(1, n)]

    def star(n):
        return [(1, i) for i in range(2, n + 1)]

    def balanced(n):
        return [(i // 2, i) for i in range(2, n + 1)]

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    return [
        fmt(1, []),
        fmt(2, [(1, 2)]),
        fmt(6, star(6)),
        fmt(6, line(6)),
        fmt(5, [(1, 3), (1, 2), (3, 4), (3, 5)]),
        fmt(31, balanced(31)),
        fmt(1000, random_tree(1000)),
        fmt(10000, random_tree(10000)),
        fmt(30000, line(30000)),
    ]
