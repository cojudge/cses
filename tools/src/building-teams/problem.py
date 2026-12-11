DIFFICULTY = 'Easy'
COMPARE = 'checker'

STATEMENT = '''
A class has `n` pupils and `m` friendships between pairs of them. Split the pupils into two teams so that no two friends end up in the same team. The teams may have any sizes (one of them may even be empty).

**Input**

- The first line contains `n` and `m`. The pupils are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: pupils `a` and `b` are friends.

No pupil is friends with themself, and each friendship is listed at most once.

**Output**

Print `n` numbers: for each pupil `1, 2, ..., n`, print `1` or `2`, the team they join. If there are several answers, print any of them.

If no valid split exists, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['This asks whether the friendship graph is bipartite.',
         'Colour each component with BFS, giving every neighbour the opposite colour; a conflict means IMPOSSIBLE.']

SAMPLES = [('5 3\n1 2\n1 3\n4 5\n', '1 2 2 1 2\n')]


def edges_str(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def bipartite(rng, n, m, extra_odd=False):
    side = [rng.randrange(2) for _ in range(n + 1)]
    left = [v for v in range(1, n + 1) if side[v] == 0]
    right = [v for v in range(1, n + 1) if side[v] == 1]
    edges = set()
    while len(edges) < m:
        a, b = rng.choice(left), rng.choice(right)
        if rng.random() < 0.5:
            a, b = b, a
        if (b, a) not in edges:
            edges.add((a, b))
    edges = list(edges)
    if extra_odd:
        while True:
            a, b = rng.sample(left, 2)
            if (a, b) not in edges and (b, a) not in edges:
                edges.append((a, b))
                break
    rng.shuffle(edges)
    return edges_str(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '3 3\n1 2\n2 3\n3 1\n', '4 1\n2 3\n', '4 4\n1 2\n2 3\n3 4\n4 1\n']
    tests.append(bipartite(rng, 10, 12))
    tests.append(bipartite(rng, 1000, 2000, True))
    tests.append(bipartite(rng, 2000, 2400))
    # long odd cycle hidden in a big graph
    n = 15000
    cyc = list(range(1, n + 1))
    rng.shuffle(cyc)
    cyc = cyc[:14999]  # odd length
    edges = [(cyc[i], cyc[(i + 1) % len(cyc)]) for i in range(len(cyc))]
    rng.shuffle(edges)
    tests.append(edges_str(n, edges))
    tests.append(bipartite(rng, 60000, 75000))
    return tests
