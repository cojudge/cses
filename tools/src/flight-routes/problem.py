DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` one-way flights with prices. Find the prices of the `k` cheapest routes from city `1` to city `n`. A route may visit cities (including `1` and `n`) several times, and different routes with the same price are counted separately.

**Input**

- The first line contains `n`, `m` and `k`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` with price `c`.

There are at least `k` different routes from city `1` to city `n`.

**Output**

Print `k` integers: the prices of the `k` cheapest routes in non-decreasing order.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
- 1 ≤ k ≤ 10
'''

HINTS = ['Modify Dijkstra so that each city may be popped from the priority queue up to k times.',
         'The j-th time a city is popped, its key is the price of its j-th cheapest route.']

SAMPLES = [('4 6 3\n1 2 1\n1 3 3\n2 3 2\n2 4 6\n3 2 8\n3 4 1\n', '4 4 7\n')]


def fmt(n, k, edges):
    return f'{n} {len(edges)} {k}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)


def gen(rng):
    tests = ['2 1 1\n1 2 5\n',
             '2 3 3\n1 2 4\n1 2 4\n1 2 4\n',                   # equal prices count separately
             '2 2 10\n1 2 1\n2 1 1\n',                         # loop through 1 and n repeatedly
             '3 3 4\n1 2 1\n2 2 1\n2 3 1000000000\n']          # self loop
    def graph(n, m, k, cmax):
        perm = list(range(2, n))
        rng.shuffle(perm)
        order = [1] + perm + [n]
        edges = [(order[i], order[i + 1], rng.randint(1, cmax)) for i in range(n - 1)]
        edges.append((n, 1, rng.randint(1, cmax)))  # guarantees infinitely many routes
        while len(edges) < m:
            edges.append((rng.randint(1, n), rng.randint(1, n), rng.randint(1, cmax)))
        rng.shuffle(edges)
        return fmt(n, k, edges)
    tests += [graph(10, 25, 10, 10), graph(500, 1500, 7, 10**9), graph(1500, 3000, 10, 100)]
    tests.append(graph(16000, 16000, 10, 10))
    # many parallel cheap paths with equal prices
    n = 1000
    edges = []
    for i in range(1, n):
        edges.append((i, i + 1, 1))
        edges.append((i, i + 1, 1))
    tests.append(fmt(n, 10, edges))
    return tests
