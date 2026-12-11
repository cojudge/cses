DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
Syrjälä's network is a tree with `n` computers and `n - 1` connections: every connection is a bridge, so if any single connection breaks, the network splits. Add the minimum possible number of new connections (between any pairs of computers) so that the network remains connected even if any single connection breaks — equivalently, the resulting network has no bridges.

**Input**

- The first line contains `n`.
- Each of the next `n - 1` lines contains two integers `a b`: a connection between computers `a` and `b`. The connections form a tree.

**Output**

First print `k`, the minimum number of new connections. Then print `k` lines, each with two integers `a b` describing a new connection. Any valid minimum solution may be printed.

**Constraints:**

- 3 ≤ n ≤ 10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Every leaf edge must end up on a cycle, which needs an added connection incident to that leaf; this gives a lower bound of ceil(L / 2) for L leaves.',
         'List the leaves in DFS order around the tree and pair leaf i with leaf i + L/2 (indices modulo L); the resulting leaf-to-leaf paths cover every tree edge.']

SAMPLES = [('5\n1 2\n1 3\n3 4\n3 5\n', '2\n2 4\n4 5\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    caterpillar = [(i, i + 1) for i in range(1, 2000)]
    caterpillar += [(2000 + i, i) for i in range(1, 2001)]

    return [
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(10, [(1, i) for i in range(2, 11)]),
        fmt(6, [(3, 1), (3, 2), (3, 4), (4, 5), (4, 6)]),
        fmt(1000, [(i // 2, i) for i in range(2, 1001)]),
        fmt(4000, caterpillar),
        fmt(16000, random_tree(16000)),
    ]
