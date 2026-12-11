DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` one-way routes. A route from city `a` to city `b` can carry at most `r` parcels, and carrying one parcel along it costs `c`. You must send `k` parcels from city `1` to city `n`; parcels may travel along different paths.

What is the minimum total cost?

**Input**

- The first line contains `n`, `m` and `k`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains four integers `a`, `b`, `r`, `c`: a route from `a` to `b` with capacity `r` and cost `c` per parcel.

**Output**

Print the minimum total cost, or `-1` if `k` parcels cannot be delivered.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ k ≤ 100
- 1 ≤ a, b ≤ n
- 1 ≤ r, c ≤ 1000
'''

HINTS = ['This is a minimum-cost flow of value k from city 1 to city n.',
         'Repeatedly find a cheapest path in the residual graph (reverse arcs have negative cost, so use Bellman–Ford/SPFA) and push as much as possible along it, never more than the parcels still left.']

SAMPLES = [('4 5 3\n1 2 5 100\n1 3 10 50\n1 4 7 500\n2 4 8 350\n3 4 2 100\n', '750\n')]


def fmt(n, k, edges):
    return f'{n} {len(edges)} {k}\n' + ''.join(f'{a} {b} {r} {c}\n' for a, b, r, c in edges)


def rand(rng, n, m, k, rmax, cmax):
    return fmt(n, k, [(rng.randint(1, n), rng.randint(1, n), rng.randint(1, rmax), rng.randint(1, cmax)) for _ in range(m)])


def gen(rng):
    tests = ['2 1 1\n1 2 1 1000\n', '2 1 2\n1 2 1 1000\n', '3 2 5\n1 2 10 1\n3 2 10 1\n',
             # the cheapest single path must be partly undone to fit all parcels
             fmt(4, 2, [(1, 2, 1, 1), (2, 3, 1, 1), (3, 4, 1, 1), (1, 3, 1, 10), (2, 4, 1, 10)])]
    tests += [rand(rng, 6, 15, 5, 3, 10), rand(rng, 50, 200, 30, 5, 100), rand(rng, 500, 1000, 100, 1000, 1000)]
    # layered graph with unit capacities: about 100 augmentations
    n = 500
    layers = [list(range(2 + 49 * i, 2 + 49 * (i + 1))) for i in range(10)]
    edges = [(1, v, 1, rng.randint(1, 1000)) for v in layers[0]] + [(v, n, 1, rng.randint(1, 1000)) for v in layers[-1]]
    while len(edges) < 1000:
        i = rng.randrange(9)
        edges.append((rng.choice(layers[i]), rng.choice(layers[i + 1]), rng.randint(1, 3), rng.randint(1, 1000)))
    tests.append(fmt(n, 100, edges))
    tests.append(fmt(n, 49, edges))
    return tests
