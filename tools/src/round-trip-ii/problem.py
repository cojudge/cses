DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A country has `n` cities and `m` one-way flights. Plan a round trip that starts in some city, flies through at least one other city and returns to the start, using only flights in their given direction. All cities on the trip except the repeated start/end city must be distinct.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

Every flight goes between two different cities.

**Output**

Print `k`, the number of cities on the trip counting the start city twice, followed by the `k` cities in the order they are visited. If there are several answers, print any of them.

If no round trip exists, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Use a DFS that marks cities as "on the current path" and "finished".',
         'An edge to a city that is still on the current path closes a directed cycle; edges to finished cities do not.']

SAMPLES = [('4 5\n1 3\n2 1\n2 4\n3 2\n3 4\n', '4\n2 1 3 2\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def dag(rng, n, m, back=None):
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = set()
    while len(edges) < m:
        i, j = sorted(rng.sample(range(n), 2))
        edges.add((perm[i], perm[j]))
    edges = list(edges)
    if back:
        i = rng.randrange(n - back)
        edges.append((perm[i + back], perm[i]))
        for t in range(i, i + back):
            edges.append((perm[t], perm[t + 1]))
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '2 2\n1 2\n2 1\n', '3 3\n1 2\n2 3\n1 3\n',
             '4 4\n1 2\n2 1\n3 4\n4 3\n',
             '5 6\n1 2\n1 3\n2 4\n3 4\n4 5\n2 5\n']  # cross edges, no cycle
    tests += [dag(rng, 10, 20), dag(rng, 500, 1500, back=10), dag(rng, 1500, 3000)]
    tests.append(fmt(30000, [(a, c) for i in range(9999) for a in (3*i+1, 3*i+2, 3*i+3) for c in (3*i+4, 3*i+5, 3*i+6)]))
    # long directed cycle through every city
    n = 8000
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    tests.append(fmt(n, [(perm[i], perm[(i + 1) % n]) for i in range(n)]))
    tests.append(dag(rng, 1000, 2000, back=200))
    return tests
