DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
There are `n` cities and `m` one-way flights, and the flights contain no directed cycle. You want to travel from city `1` to city `n` using one or more flights, visiting as many cities as possible.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

**Output**

Print the maximum number of cities on a route (including cities `1` and `n`), and then the cities of such a route in order. If there are several answers, print any of them.

If city `n` cannot be reached from city `1`, print `IMPOSSIBLE`.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Process the cities in topological order and keep, for each city, the longest route from city 1 that ends there.',
         'Cities not reachable from city 1 must not be used as starting points.']

SAMPLES = [('5 5\n1 2\n2 5\n1 3\n3 4\n4 5\n', '4\n1 3 4 5\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def dag(rng, n, m, span=None):
    """Random DAG; 1 is first and n last in the hidden topological order."""
    mid = list(range(2, n))
    rng.shuffle(mid)
    order = [1] + mid + [n]
    edges = []
    for _ in range(m):
        i = rng.randrange(n - 1)
        j = rng.randint(i + 1, min(n - 1, i + span)) if span else rng.randint(i + 1, n - 1)
        edges.append((order[i], order[j]))
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '2 1\n2 1\n', '3 2\n2 1\n2 3\n',
             '4 3\n2 3\n3 4\n1 4\n',          # longer path exists but does not start at 1
             '3 3\n1 2\n2 3\n1 3\n']
    tests += [dag(rng, 10, 15), dag(rng, 1000, 3000, span=20), dag(rng, 2000, 4000, span=5)]
    tests.append(fmt(70000, [(i, i + 1) for i in range(1, 70000)]))
    tests.append(dag(rng, 3000, 3000))
    return tests
