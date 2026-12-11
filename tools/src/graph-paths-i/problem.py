DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a directed graph with `n` nodes and `m` edges. Count the paths from node `1` to node `n` that use exactly `k` edges. A path may visit nodes and edges several times.

**Input**

- The first line contains `n`, `m` and `k`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge from `a` to `b`.

**Output**

Print the number of paths modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ m ≤ n(n−1)
- 1 ≤ k ≤ 10^9
- 1 ≤ a, b ≤ n
'''

HINTS = ['If A is the adjacency matrix, entry (1, n) of A^k counts the walks of length k from 1 to n.',
         'Compute A^k with fast exponentiation by repeated squaring; reduce every product modulo 10^9+7.']

SAMPLES = [('3 4 8\n1 2\n2 3\n3 1\n3 2\n', '2\n')]


def graph(rng, n, m, k):
    pairs = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]
    edges = rng.sample(pairs, m)
    return f'{n} {m} {k}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def gen(rng):
    return ['2 1 1\n1 2\n', '2 1 2\n1 2\n', '2 2 1000000000\n1 2\n2 1\n',
            '3 2 5\n2 3\n3 2\n',
            graph(rng, 5, 10, 7), graph(rng, 20, 100, 123456),
            graph(rng, 100, 9900, 10**9), graph(rng, 100, 3000, 999999999)]
