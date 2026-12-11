DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a rooted tree with `n` nodes, numbered `1, 2, ..., n`, where node `1` is the root. Every node has a color. The subtree of a node consists of the node together with all nodes below it in the tree.

For each node, determine how many distinct colors appear in its subtree. A color that occurs several times in the subtree is counted only once.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `c[1], ..., c[n]`: the color of each node.
- Then there are `n - 1` lines describing the edges, each with two integers `a` and `b`.

**Output**

Print `n` integers, separated by spaces: for each node `1, 2, ..., n` in order, the number of distinct colors in its subtree.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c[i] ≤ 10^9
'''

HINTS = ['Flatten the tree with a depth-first order so every subtree is one contiguous range, then count distinct values in each range offline.',
         'Sweeping the flattened order from left to right, keep a marker only at the latest occurrence of each color; a Fenwick tree counts the markers inside any range.']

SAMPLES = [('5\n2 3 2 2 1\n1 2\n1 3\n3 4\n3 5\n', '3 1 2 1 1\n')]


def gen(rng):
    def fmt(n, colors, edges):
        return (f'{n}\n'
                + ' '.join(map(str, colors)) + '\n'
                + ''.join(f'{a} {b}\n' for a, b in edges))

    def chain(n):
        return [(i, i + 1) for i in range(1, n)]

    def star(n):
        return [(1, i) for i in range(2, n + 1)]

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    repeated = [10 ** 9 if i % 3 == 0 else (999999999 if i % 3 == 1 else 7) for i in range(1000)]

    return [
        fmt(1, [42], []),
        fmt(6, [7] * 6, chain(6)),
        fmt(8, list(range(1, 9)), star(8)),
        fmt(1000, repeated, chain(1000)),
        fmt(1000, [rng.randint(1, 20) for _ in range(1000)], random_tree(1000)),
        fmt(8000, [rng.randint(1, 100) for _ in range(8000)], random_tree(8000)),
        fmt(100000, [rng.randint(1, 100) for _ in range(100000)], chain(100000)),
    ]
