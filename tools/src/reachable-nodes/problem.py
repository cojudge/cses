DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a directed acyclic graph (DAG) with `n` nodes and `m` edges. For each node, calculate how many nodes can be reached from it by following directed edges, including the node itself.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two distinct integers `a` and `b`: there is a directed edge from `a` to `b`.

**Output**

Print `n` integers, separated by spaces: for each node `1, 2, ..., n` in order, the number of nodes reachable from it (including itself).

**Constraints:**

- 1 ≤ n ≤ 5·10^4
- 1 ≤ m ≤ 10^5
'''

HINTS = ['Processing nodes in reverse topological order, the reachable set of a node is itself plus the union of its successors\' reachable sets.',
         'Store reachable sets as bitsets and free each one once its last predecessor has been processed.']

SAMPLES = [('5 6\n1 2\n1 3\n1 4\n2 3\n3 5\n4 5\n', '5 3 2 2 1\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def chain(first, count):
        return [(first + i, first + i + 1) for i in range(count - 1)]

    def diamond_pairs(pairs):
        edges = []
        prev = [1]
        node = 2
        for _ in range(pairs):
            layer = [node, node + 1]
            node += 2
            for a in prev:
                for b in layer:
                    edges.append((a, b))
            prev = layer
        sink = node
        for a in prev:
            edges.append((a, sink))
        return edges

    def binary_tree(n):
        edges = []
        for i in range(1, n + 1):
            for child in (2 * i, 2 * i + 1):
                if child <= n:
                    edges.append((i, child))
        return edges

    def random_dag(n, m):
        edges = set()
        while len(edges) < m:
            a = rng.randint(1, n - 1)
            b = rng.randint(a + 1, n)
            edges.add((a, b))
        return sorted(edges)

    def layered(layers, width):
        def node(layer, idx):
            return layer * width + idx + 1

        edges = []
        for layer in range(layers - 1):
            for idx in range(width):
                edges.append((node(layer, idx), node(layer + 1, idx)))
                if idx + 1 < width:
                    edges.append((node(layer, idx), node(layer + 1, idx + 1)))
        return edges

    return [
        fmt(2, [(1, 2)]),
        fmt(10, chain(1, 10)),
        fmt(22, diamond_pairs(10)),
        fmt(4095, binary_tree(4095)),
        fmt(1500, random_dag(1500, 4000)),
        fmt(40000, layered(400, 100)),
    ]
