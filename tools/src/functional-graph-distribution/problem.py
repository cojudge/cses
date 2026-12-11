DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A functional graph is a directed graph in which every node has exactly one outgoing edge (self-loops are allowed). Its components are the connected components of the underlying undirected graph.

For every `k = 1, 2, ..., n`, count the functional graphs on the labelled nodes `1, 2, ..., n` that have exactly `k` components.

**Input**

A single line with the integer `n`.

**Output**

`n` lines: for each `k = 1, 2, ..., n`, the number of functional graphs with `k` components, modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 5000
'''

HINTS = [
    'Every component contains exactly one cycle, and the nodes on cycles form a permutation of themselves; the remaining nodes form trees hanging off the cycle nodes.',
    'With j cycle nodes, there are C(n, j) · j · n^(n−j−1) ways to attach the other nodes as a forest rooted at them (1 if j = n), and the cycle nodes form a permutation with k cycles in c(j, k) ways (Stirling numbers of the first kind).',
]

SAMPLES = [('3\n', '17\n9\n1\n')]


def gen(rng):
    return [f'{n}\n' for n in [1, 2, 4, 5, 6, 10, 100, 999, rng.randint(1000, 3000), 5000]]
