DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a tree with `n` nodes, numbered `1, 2, ..., n`. The distance between two nodes is the number of edges on the path connecting them.

For each node, find the greatest of its distances to all other nodes — that is, the length of the longest path that starts at that node.

**Input**

- The first line contains `n`.
- Then there are `n - 1` lines, each with two integers `a` and `b` meaning there is an edge between nodes `a` and `b`.

**Output**

`n` integers, separated by spaces: for each node `1, 2, ..., n` in order, its maximum distance to another node.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Compute downward heights bottom-up, then reroot: for a child, the best path that leaves its subtree goes through its parent, avoiding that branch of the child.']

SAMPLES = [('5\n1 2\n1 3\n3 4\n3 5\n', '2 3 2 3 3\n')]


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
        fmt(8000, random_tree(8000)),
        fmt(100000, line(100000)),
    ]
