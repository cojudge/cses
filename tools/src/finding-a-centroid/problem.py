DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are given a tree with `n` nodes, numbered `1, 2, ..., n`.

A *centroid* of the tree is a node such that, when the node is removed, every remaining connected component has at most `n / 2` nodes (rounded down). Every tree has at least one centroid.

Find one centroid of the given tree.

**Input**

- The first line contains `n`.
- Then there are `n - 1` lines describing the edges, each with two integers `a` and `b`: an edge between nodes `a` and `b`.

**Output**

Print one integer: a centroid node. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Root the tree and compute subtree sizes; a centroid has no side larger than n / 2.',
         'Start anywhere and repeatedly move to a neighbour whose side contains more than n / 2 nodes.']

SAMPLES = [('5\n1 2\n2 3\n3 4\n3 5\n', '3\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def chain(n):
        return [(i, i + 1) for i in range(1, n)]

    def star(n):
        return [(1, i) for i in range(2, n + 1)]

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    def balanced(n):
        return [(i // 2, i) for i in range(2, n + 1)]

    return [
        fmt(1, []),
        fmt(2, [(1, 2)]),
        fmt(5, chain(5)),
        fmt(8, star(8)),
        fmt(31, balanced(31)),
        fmt(1000, random_tree(1000)),
        fmt(12000, random_tree(12000)),
        fmt(100000, chain(100000)),
    ]
