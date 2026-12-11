DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` two-way roads, but every road is broken. Repairing a road has a known cost. Choose roads to repair so that every city can reach every other city through repaired roads, with the smallest possible total cost.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a road between `a` and `b` whose repair costs `c`.

No road joins a city to itself, and there is at most one road between any two cities.

**Output**

Print the minimum total repair cost, or `IMPOSSIBLE` if the cities cannot all be connected.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['This is a minimum spanning tree. Sort the roads by cost and add each one that joins two different components (Kruskal).',
         'The total can exceed 32-bit integers.']

SAMPLES = [('5 6\n1 2 3\n2 3 5\n2 4 2\n3 4 8\n5 1 7\n5 4 4\n', '14\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)


def graph(rng, n, m, cmax, connected=True):
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    have = set()
    edges = []
    if connected:
        for i in range(1, n):
            a, b = perm[i], perm[rng.randrange(i)]
            have.add((min(a, b), max(a, b)))
            edges.append((a, b, rng.randint(1, cmax)))
    while len(edges) < m:
        a, b = rng.sample(range(1, n + 1), 2)
        key = (min(a, b), max(a, b))
        if key in have:
            continue
        have.add(key)
        edges.append((a, b, rng.randint(1, cmax)))
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['2 1\n1 2 1000000000\n', '3 1\n1 2 5\n', '4 2\n1 2 1\n3 4 1\n']
    tests += [graph(rng, 10, 20, 10), graph(rng, 400, 1200, 10**9), graph(rng, 1000, 900, 10, connected=False)]
    tests.append(graph(rng, 1800, 1800, 10**9))  # total ~10^12, overflows 32 bits
    tests.append(graph(rng, 35000, 38000, 100))
    tests.append(graph(rng, 1200, 2400, 3))
    return tests
