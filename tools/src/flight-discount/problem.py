DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` one-way flights, each with a price. You want the cheapest trip from city `1` to city `n`. You own one discount coupon that halves the price of a single flight on your trip: a flight of price `x` then costs `⌊x/2⌋`. The coupon can be used at most once.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` with price `c`.

City `n` can always be reached from city `1`.

**Output**

Print the minimum total price of a trip from city `1` to city `n`.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['Run Dijkstra on states (city, coupon used or not): each flight gives a full-price move and, from an unused state, a half-price move to the used state.',
         'Alternatively combine distances from city 1 and distances to city n in the reversed graph for every flight.']

SAMPLES = [('3 4\n1 2 3\n2 3 1\n1 3 7\n2 1 5\n', '2\n')]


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
    tests = ['2 1\n1 2 1\n', '2 1\n1 2 1000000000\n',
             # cheapest full-price route differs from the best discounted route
             '4 4\n1 2 10\n2 4 10\n1 3 1\n3 4 25\n',
             '3 3\n1 2 1000000000\n2 3 1000000000\n1 3 1999999999\n']
    tests.append(graph(rng, 10, 20, 20))
    tests.append(graph(rng, 1000, 2000, 100))
    # long chain of expensive flights: totals near 10^14
    n = 4000
    tests.append(fmt(n, [(i, i + 1, 10**9 - i % 7) for i in range(1, n)] + [(1, n, 10**9)]))
    tests.append(graph(rng, 16000, 16000, 10))
    tests.append(graph(rng, 1500, 3000, 1000))
    return tests
