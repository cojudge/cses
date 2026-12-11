DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A tournament is a directed graph in which every pair of distinct nodes is joined by exactly one directed edge (in one of the two directions).

For every `k = 1, 2, ..., n`, count the tournaments on the labelled nodes `1, 2, ..., n` that have exactly `k` strongly connected components.

**Input**

A single line with the integer `n`.

**Output**

`n` lines: for each `k = 1, 2, ..., n`, the number of tournaments with `k` strongly connected components, modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 500
'''

HINTS = [
    'Contracting the strongly connected components of a tournament gives a transitive tournament: the components are linearly ordered and all edges between two components point the same way.',
    'Count strongly connected tournaments S(m) by subtracting from 2^(m(m−1)/2) the tournaments whose first component has size i < m. Then build the answer by choosing the first component.',
]

SAMPLES = [('3\n', '2\n0\n6\n')]


def gen(rng):
    return [f'{n}\n' for n in [1, 2, 4, 5, 6, 10, 50, 123, 499, 500]]
