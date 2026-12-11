DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` two-way roads, each with a length. Answer `q` queries: what is the length of the shortest route between cities `a` and `b`?

**Input**

- The first line contains `n`, `m` and `q`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a road of length `c` between `a` and `b`.
- Each of the next `q` lines contains two integers `a` and `b`: a query.

There may be several roads between the same pair of cities.

**Output**

For each query print the length of the shortest route, or `-1` if there is no route.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ m ≤ n^2
- 1 ≤ q ≤ 10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['With n ≤ 500 you can precompute all pairs at once with Floyd–Warshall.',
         'Keep only the shortest of parallel roads, and remember that the distance from a city to itself is 0.']

SAMPLES = [('4 3 5\n1 2 5\n1 3 9\n2 3 3\n1 2\n2 1\n1 3\n1 4\n3 2\n', '5\n5\n8\n-1\n3\n')]


def case(rng, n, m, q, cmax, comps=1):
    label = [rng.randrange(comps) for _ in range(n + 1)]
    edges = []
    while len(edges) < m:
        a, b = rng.randint(1, n), rng.randint(1, n)
        if label[a] == label[b] and a != b:
            edges.append((a, b, rng.randint(1, cmax)))
    qs = [(rng.randint(1, n), rng.randint(1, n)) for _ in range(q)]
    return (f'{n} {m} {q}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)
            + ''.join(f'{a} {b}\n' for a, b in qs))


def gen(rng):
    tests = ['2 1 3\n1 2 1000000000\n1 1\n1 2\n2 1\n',
              '3 3 2\n1 2 10\n1 2 3\n2 1 7\n2 1\n1 3\n']  # parallel roads, larger one last
    tests.append(case(rng, 10, 15, 30, 20))
    tests.append(case(rng, 100, 300, 1000, 10**9, comps=3))
    # long chain with heavy roads: distances near 5·10^11
    n = 500
    chain = ''.join(f'{i} {i + 1} 1000000000\n' for i in range(1, n))
    tests.append(f'{n} {n - 1} 3\n' + chain + '1 500\n500 1\n250 250\n')
    tests.append(case(rng, 500, 12000, 4000, 1000))
    tests.append(case(rng, 300, 5000, 2000, 1000, comps=2))
    return tests
