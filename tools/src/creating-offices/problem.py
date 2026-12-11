DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
There are `n` cities connected by `n - 1` roads forming a tree. The distance between two cities is the number of roads on their unique route. A company wants to open offices in some cities, subject to every pair of offices being at distance at least `d`. Find the maximum possible number of offices and one set of cities attaining it.

**Input**

- The first line contains `n` and `d`.
- Each of the next `n - 1` lines contains two integers `a b`: a road between cities `a` and `b`.

**Output**

First print `k`, the maximum number of offices. Then print `k` cities that will have offices, separated by spaces. Any valid optimal set may be printed.

**Constraints:**

- 1 ≤ n, d ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Root the tree and DP over the distance from each node to the nearest selected office in its subtree (capped at d).',
         'Merge children keeping only compatible nearest-selected distances (their sum through the parent must reach d); reconstruct the choices afterwards.']

SAMPLES = [('5 3\n1 2\n2 3\n3 4\n3 5\n', '2\n1 4\n')]


def gen(rng):
    def fmt(n, d, edges):
        return f'{n} {d}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def random_tree(n):
        return [(rng.randint(1, i - 1), i) for i in range(2, n + 1)]

    caterpillar = [(i, i + 1) for i in range(1, 1500)]
    caterpillar += [(1500 + i, i) for i in range(1, 1501)]

    return [
        fmt(1, 1, []),
        fmt(10, 3, [(i, i + 1) for i in range(1, 10)]),
        fmt(10, 2, [(1, i) for i in range(2, 11)]),
        fmt(1000, 10, [(i // 2, i) for i in range(2, 1001)]),
        fmt(4000, 100, random_tree(4000)),
        fmt(3000, 100, caterpillar),
        fmt(14000, 2, random_tree(14000)),
    ]
