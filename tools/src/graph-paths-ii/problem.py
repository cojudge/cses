DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a directed graph with `n` nodes and `m` weighted edges. Find the minimum total weight of a path from node `1` to node `n` that uses exactly `k` edges. A path may visit nodes and edges several times.

**Input**

- The first line contains `n`, `m` and `k`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: an edge from `a` to `b` with weight `c`.

**Output**

Print the minimum weight, or `-1` if no path with exactly `k` edges exists.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ m ≤ n(n−1)
- 1 ≤ k ≤ 10^9
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['Replace (+, ×) by (min, +) in matrix multiplication: the (min,+) product of two distance matrices gives shortest walks with the combined number of edges.',
         'Raise the weight matrix to the k-th power by repeated squaring. Weights reach 10^18, so use 64-bit integers and a separate "no path" marker.']

SAMPLES = [('3 4 8\n1 2 5\n2 3 4\n3 1 1\n3 2 2\n', '27\n')]


def graph(rng, n, m, k, cmax):
    pairs = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]
    edges = rng.sample(pairs, m)
    return f'{n} {m} {k}\n' + ''.join(f'{a} {b} {rng.randint(1, cmax)}\n' for a, b in edges)


def gen(rng):
    return ['2 1 1\n1 2 7\n', '2 1 2\n1 2 7\n', '2 2 1000000000\n1 2 1000000000\n2 1 1000000000\n',
            # a direct cheap edge exists, but exactly 3 edges are required
            '3 3 3\n1 3 1\n1 2 100\n2 1 100\n',
            '4 5 3\n1 4 1\n1 2 5\n2 3 5\n3 4 5\n2 1 1\n',
            graph(rng, 5, 12, 7, 10), graph(rng, 30, 200, 123457, 10**9),
            graph(rng, 100, 9900, 10**9, 10**9), graph(rng, 100, 300, 999999999, 1000)]
