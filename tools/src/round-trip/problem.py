DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A country has `n` cities and `m` two-way roads. Plan a round trip: it starts in some city, travels through at least two other cities, and returns to the starting city. All cities on the trip other than the repeated start/end city must be distinct, and consecutive cities must be joined by a road.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`.

No road joins a city to itself, and there is at most one road between any pair of cities.

**Output**

Print `k`, the number of cities on the trip counting the start city twice, followed by the `k` cities in the order they are visited (the first and last are the same). If there are several answers, print any of them.

If no round trip exists, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['A round trip is a cycle. A graph without cycles is a forest.',
         'During a DFS, an edge to an already visited vertex other than the parent closes a cycle; walk up the DFS parents to list it.']

SAMPLES = [('5 6\n1 3\n1 2\n5 3\n1 5\n2 4\n4 5\n', '4\n3 5 1 3\n')]


def edges_str(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def forest(rng, n, extra_cycle=0):
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = []
    for i in range(1, n):
        if rng.random() < 0.95:
            edges.append((perm[i], perm[rng.randrange(max(0, i - 3), i)]))
    if extra_cycle:
        # connect two vertices of the same tree path that are far apart
        have = set(edges) | {(b, a) for a, b in edges}
        while True:
            i = rng.randrange(n - extra_cycle)
            a, b = perm[i], perm[i + extra_cycle]
            if (a, b) not in have:
                edges.append((a, b))
                break
    rng.shuffle(edges)
    return edges_str(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '3 3\n1 2\n2 3\n3 1\n', '3 2\n1 2\n2 3\n',
              '10 3\n7 8\n8 9\n9 7\n',          # cycle among isolated cities (m < n)
              '6 7\n1 2\n2 3\n3 1\n4 5\n5 6\n6 4\n1 4\n']
    tests.append(forest(rng, 1000))
    tests.append(forest(rng, 1000, 5))
    tests.append(edges_str(40000, [(i, i + 1) for i in range(1, 40000)]))
    # one long cycle: path through all cities closed at the end
    n = 12000
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = [(perm[i], perm[i + 1]) for i in range(n - 1)] + [(perm[-1], perm[0])]
    rng.shuffle(edges)
    tests.append(edges_str(n, edges))
    tests.append(forest(rng, 2000, 3))
    return tests
