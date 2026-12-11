DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities connected by `m` two-way roads, and `k` of the cities have a shop. For every city, find the distance (number of roads) to the nearest shop located in a **different** city.

**Input**

- The first line contains `n`, `m` and `k`. The cities are numbered `1, 2, ..., n`.
- The second line contains `k` distinct integers: the cities that have a shop.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`.

**Output**

Print `n` integers: for each city, the distance to the nearest shop in another city, or `-1` if there is none.

**Constraints:**

- 1 ≤ k ≤ n ≤ 10^5
- 0 ≤ m ≤ 2·10^5
'''

HINTS = ['A single multi-source BFS gives the nearest shop, but a city with a shop needs the nearest OTHER shop.',
         'Run the BFS on (city, source shop) pairs and let every city be reached by at most two different shops; the second one answers cities that have their own shop.']

SAMPLES = [('9 6 4\n2 4 5 7\n1 2\n1 3\n1 8\n2 4\n3 4\n5 6\n', '1 1 1 1 -1 1 -1 2 -1\n')]


def case(rng, n, m, k, span=None):
    shops = rng.sample(range(1, n + 1), k)
    edges = set()
    while len(edges) < m:
        a = rng.randint(1, n)
        b = rng.randint(max(1, a - span), min(n, a + span)) if span else rng.randint(1, n)
        if a != b:
            edges.add((min(a, b), max(a, b)))
    edges = sorted(edges)
    return f'{n} {len(edges)} {k}\n' + ' '.join(map(str, shops)) + '\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def gen(rng):
    return ['1 0 1\n1\n', '2 1 1\n2\n1 2\n', '2 1 2\n1 2\n1 2\n', '3 0 2\n1 3\n',
            case(rng, 10, 12, 3), case(rng, 1000, 1200, 5, span=10), case(rng, 1500, 2200, 1200, span=50),
            case(rng, 30000, 60000, 12000, span=20)]
