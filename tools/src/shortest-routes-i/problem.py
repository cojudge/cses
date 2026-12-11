DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` one-way flights. Each flight goes from city `a` to city `b` and has a length `c`. Find the length of the shortest route from city `1` to every city.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` of length `c`.

Every city can be reached from city `1`.

**Output**

Print `n` integers: the shortest route lengths from city `1` to cities `1, 2, ..., n`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['All lengths are positive: use Dijkstra with a priority queue.',
         'Distances can reach about 10^14, so use 64-bit integers.']

SAMPLES = [('3 4\n1 2 6\n1 3 2\n3 2 3\n1 3 4\n', '0 5 2\n')]


def graph(rng, n, m, cmax, chain_cost=None):
    perm = list(range(2, n + 1))
    rng.shuffle(perm)
    order = [1] + perm
    edges = []
    for i in range(1, n):  # a spanning arborescence keeps everything reachable
        p = order[rng.randrange(max(0, i - 5), i)] if chain_cost is None else order[i - 1]
        edges.append((p, order[i], chain_cost or rng.randint(1, cmax)))
    while len(edges) < m:
        edges.append((rng.randint(1, n), rng.randint(1, n), rng.randint(1, cmax)))
    rng.shuffle(edges)
    return f'{n} {m}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)


def gen(rng):
    return [
        '1 1\n1 1 5\n',
        '2 3\n1 2 10\n1 2 3\n2 1 1\n',
        graph(rng, 10, 20, 10),
        graph(rng, 500, 1500, 10**9),
        graph(rng, 1000, 1000, 10**9, chain_cost=10**9),  # answers up to ~3·10^13
        graph(rng, 1200, 2400, 100),
        graph(rng, 40000, 42000, 10),
    ]
