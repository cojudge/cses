DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A game has `n` planets and `m` one-way teleporters. Two planets `a` and `b` belong to the same kingdom exactly when you can travel both from `a` to `b` and from `b` to `a`. Determine the kingdom of every planet.

**Input**

- The first line contains `n` and `m`. The planets are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from planet `a` to planet `b`.

**Output**

First print `k`, the number of kingdoms. Then print `n` integers: for each planet, a kingdom label between `1` and `k`. Planets get the same label exactly when they are in the same kingdom. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Kingdoms are the strongly connected components.',
         'Kosaraju: order planets by DFS finishing time, then search the reversed graph in reverse finishing order; each search finds one kingdom.']

SAMPLES = [('5 6\n1 2\n2 3\n3 1\n3 4\n4 5\n5 4\n', '2\n1 1 1 2 2\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def clustered(rng, n, m, k):
    """k groups, each a cycle (an SCC), plus random edges going forward between groups."""
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    cuts = sorted(rng.sample(range(1, n), k - 1)) if k > 1 else []
    bounds = [0] + cuts + [n]
    group = {}
    edges = []
    for g in range(k):
        mem = perm[bounds[g]:bounds[g + 1]]
        for i, v in enumerate(mem):
            group[v] = g
            if len(mem) > 1:
                edges.append((v, mem[(i + 1) % len(mem)]))
    while len(edges) < m:
        a, b = rng.randint(1, n), rng.randint(1, n)
        if group[a] <= group[b]:
            edges.append((a, b))
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['1 1\n1 1\n', '2 1\n1 2\n', '2 2\n1 2\n2 1\n', '4 2\n1 2\n3 4\n']
    tests += [clustered(rng, 10, 15, 3), clustered(rng, 1000, 3000, 40), clustered(rng, 1500, 3000, 100)]
    n = 40000
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    tests.append(fmt(n, [(perm[i], perm[i + 1]) for i in range(n - 1)] + [(perm[-1], perm[0])]))  # one huge kingdom
    tests.append(clustered(rng, 2000, 4000, 300))
    return tests
