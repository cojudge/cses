DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
You are given an acyclic directed graph (DAG) with `n` nodes and `m` edges. Determine whether the vertex set can be partitioned into two directed paths (each node appears in exactly one path, consecutive nodes in a path are joined by a directed edge; not all graph edges need to be used). One of the two paths may be empty.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a directed edge from `a` to `b`.

**Output**

First print `YES` if the two paths can be formed, or `NO` otherwise. If the answer is `YES`, print the two paths on the following two lines. Each line starts with the number of nodes in the path, followed by the nodes of the path in order. If there are several solutions, print any of them.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
- 0 ≤ m ≤ 5·10^5
'''

HINTS = ['A path cover by k paths corresponds to a matching of size n - k in the bipartite graph with an edge u_left -> v_right for each DAG edge u -> v.',
         'Two paths suffice exactly when a matching of size at least n - 2 exists (Hopcroft-Karp); follow matched edges to recover the paths.']

SAMPLES = [
    ('5 4\n1 2\n1 4\n3 4\n4 5\n', 'YES\n2 1 2\n3 3 4 5\n'),
    ('5 4\n1 2\n1 3\n1 4\n1 5\n', 'NO\n'),
]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def random_dag(n, m):
        order = list(range(1, n + 1))
        rng.shuffle(order)
        edges = set()
        while len(edges) < m:
            i = rng.randint(0, n - 2)
            j = rng.randint(i + 1, n - 1)
            edges.add((order[i], order[j]))
        return sorted(edges)

    def two_chains(n):
        edges = []
        for start in (1, 2):
            node = start
            while node + 2 <= n:
                edges.append((node, node + 2))
                node += 2
            node = start
            while node + 4 <= n:
                edges.append((node, node + 4))
                node += 2
        return edges

    return [
        fmt(2, []),
        fmt(5, []),
        fmt(4, [(1, 3), (2, 3), (1, 4)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(4, [(1, 2), (1, 3), (2, 4), (3, 4)]),
        fmt(1000, random_dag(1000, 5000)),
        fmt(10000, two_chains(10000)),
    ]
