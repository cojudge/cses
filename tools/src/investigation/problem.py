DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` one-way flights with prices. You plan to fly from city `1` to city `n` and want to know:

- the minimum price of a route,
- how many minimum-price routes there are, modulo `10^9+7`,
- the minimum number of flights in a minimum-price route,
- the maximum number of flights in a minimum-price route.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` with price `c`.

City `n` can be reached from city `1`.

**Output**

Print the four requested integers.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['Run Dijkstra and, alongside each distance, maintain the count, the minimum and the maximum number of flights over the shortest routes.',
         'When a strictly shorter distance is found, reset the three values; when an equal one is found, combine them.']

SAMPLES = [('4 5\n1 4 5\n1 2 4\n2 4 5\n1 3 2\n3 4 3\n', '5 2 1 2\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)


def graph(rng, n, m, cmax):
    perm = list(range(2, n))
    rng.shuffle(perm)
    order = [1] + perm + [n]
    edges = [(order[i], order[i + 1], rng.randint(1, cmax)) for i in range(n - 1)]
    while len(edges) < m:
        edges.append((rng.randint(1, n), rng.randint(1, n), rng.randint(1, cmax)))
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['1 1\n1 1 5\n', '2 2\n1 2 7\n1 2 7\n', '2 1\n1 2 1000000000\n']
    # grid of equal-cost paths: number of shortest routes is binomial, exceeds the modulus
    w = 30
    def node(i, j):
        return i * w + j + 1
    edges = []
    for i in range(w):
        for j in range(w):
            if i + 1 < w:
                edges.append((node(i, j), node(i + 1, j), 1))
            if j + 1 < w:
                edges.append((node(i, j), node(i, j + 1), 1))
    tests.append(fmt(w * w, edges))
    # equal prices but different numbers of flights
    tests.append('5 5\n1 2 1\n2 3 1\n3 5 1\n1 4 2\n4 5 1\n')
    tests += [graph(rng, 10, 25, 3), graph(rng, 800, 2400, 5), graph(rng, 1500, 3000, 2)]
    tests.append(graph(rng, 45000, 50000, 3))
    tests.append(graph(rng, 600, 1200, 10**9))
    return tests
