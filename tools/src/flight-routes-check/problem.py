DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
There are `n` cities and `m` one-way flights. Check whether every city can be reached from every other city using the flights.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

**Output**

Print `YES` if every city can reach every other city. Otherwise print `NO` and, on the next line, two cities `a` and `b` such that `b` cannot be reached from `a`. If there are several such pairs, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['It is enough to check that city 1 reaches every city and every city reaches city 1.',
         'The second check is a search from city 1 in the graph with all flights reversed.']

SAMPLES = [('4 5\n1 2\n2 3\n3 1\n1 4\n3 4\n', 'NO\n4 2\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def strong(rng, n, m, drop=None):
    """A big cycle through all cities plus random flights; optionally redirect one cycle edge."""
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = [(perm[i], perm[(i + 1) % n]) for i in range(n)]
    while len(edges) < m:
        edges.append((rng.randint(1, n), rng.randint(1, n)))
    if drop is not None:
        edges[drop] = (perm[(drop + 1) % n], perm[drop])  # reverse one cycle edge
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['1 1\n1 1\n', '2 1\n1 2\n', '2 2\n1 2\n2 1\n', '3 2\n2 3\n3 2\n',
             '3 3\n1 2\n2 1\n3 3\n']
    tests += [strong(rng, 10, 15), strong(rng, 1000, 1000, drop=500), strong(rng, 2000, 3000)]
    tests.append(strong(rng, 20000, 18000))
    tests.append(strong(rng, 3000, 3000, drop=1500))
    return tests
