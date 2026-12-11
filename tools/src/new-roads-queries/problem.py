DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and initially no roads. On each of the next `m` days, one new road is built between two cities; roads are only added, never removed. After all roads are built, you are given `q` queries. For each query `(a, b)`, find the earliest day after which cities `a` and `b` are connected by a route (using roads built up to that day). Traveling from a city to itself takes `0` days. If they never become connected, the answer is `-1`.

**Input**

- The first line contains `n`, `m` and `q`.
- Each of the next `m` lines contains two integers `a` and `b`: the road built on that day (day 1, day 2, and so on).
- Each of the next `q` lines contains two integers `a` and `b`: a query.

**Output**

For each query, print the earliest connecting day, or `-1` if the cities never become connected.

**Constraints:**

- 1 ≤ n, m, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Connectivity is monotone in time: once connected, always connected, so each query\'s answer can be binary searched.',
         'Parallel binary search processes all queries together: group them by their midpoint day and sweep the roads once per round with a DSU.']

SAMPLES = [('5 4 3\n1 2\n2 3\n1 3\n2 5\n1 3\n3 4\n3 5\n', '2\n-1\n4\n')]


def gen(rng):
    def fmt(n, edges, queries):
        return (f'{n} {len(edges)} {len(queries)}\n'
                + ''.join(f'{a} {b}\n' for a, b in edges)
                + ''.join(f'{a} {b}\n' for a, b in queries))

    def random_pair(n):
        a = rng.randint(1, n)
        b = rng.randint(1, n)
        while b == a:
            b = rng.randint(1, n)
        return (a, b)

    def random_queries(n, count):
        return [(rng.randint(1, n), rng.randint(1, n)) for _ in range(count)]

    return [
        fmt(2, [(1, 2)], [(1, 1), (2, 2), (1, 2), (2, 1)]),
        fmt(6, [(1, 2), (2, 3), (4, 5)], [(1, 3), (1, 4), (4, 5), (6, 6), (3, 5)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)], [(1, 10), (3, 5), (10, 1), (7, 7)]),
        fmt(3, [(1, 2), (1, 2), (2, 3)], [(1, 3), (2, 3), (1, 2)]),
        fmt(1000, [random_pair(1000) for _ in range(2000)], random_queries(1000, 2000)),
        fmt(25000, [random_pair(25000) for _ in range(25000)], random_queries(25000, 25000)),
    ]
