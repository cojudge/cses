DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
You are given a tree with `n` nodes, numbered `1, 2, ..., n`. The distance between two nodes is the number of edges on the path connecting them.

The *diameter* of the tree is the largest distance between any pair of nodes. Determine this maximum distance.

**Input**

- The first line contains `n`.
- Then there are `n - 1` lines, each with two integers `a` and `b` meaning there is an edge between nodes `a` and `b`.

**Output**

One integer: the diameter of the tree.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Root the tree and combine the two longest downward paths at each node; the best combination over all nodes is the diameter.', 'Equivalently, the farthest node from an arbitrary start is one end of a diameter.']

SAMPLES = [('5\n1 2\n1 3\n3 4\n3 5\n', '3\n')]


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
        fmt(31, balanced(31)),
        fmt(1000, random_tree(1000)),
        fmt(10000, random_tree(10000)),
        fmt(200000, line(200000)),
    ]
