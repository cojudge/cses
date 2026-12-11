DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
A robber is escaping from the bank at crossing `1` to the harbour at crossing `n`. The city has `m` two-way streets. The police want to close as few streets as possible so that no route from the bank to the harbour remains.

Find the minimum number of streets to close and list them.

**Input**

- The first line contains `n` and `m`. The crossings are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a street between crossings `a` and `b`.

There is at most one street between any two crossings.

**Output**

First print `k`, the minimum number of streets to close. Then print `k` lines, each with the two crossings of a closed street. If there are several answers, print any of them.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ a, b ≤ n
'''

HINTS = ['By the max-flow min-cut theorem, the answer equals the maximum number of edge-disjoint routes; give every street capacity 1 in both directions.',
         'After the maximum flow, the crossings still reachable from 1 in the residual graph form one side of a minimum cut.']

SAMPLES = [('4 5\n1 2\n1 3\n2 3\n3 4\n1 4\n', '2\n3 4\n1 4\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def simple(rng, n, m, forbid=None):
    have = set()
    edges = []
    while len(edges) < m:
        a, b = rng.sample(range(1, n + 1), 2)
        key = (min(a, b), max(a, b))
        if key in have or (forbid and forbid(a, b)):
            continue
        have.add(key)
        edges.append((a, b))
    return edges


def gen(rng):
    tests = ['2 1\n1 2\n', '3 1\n2 3\n', '3 3\n1 2\n2 3\n1 3\n']
    tests.append(fmt(10, simple(rng, 10, 20)))
    tests.append(fmt(100, simple(rng, 100, 400)))
    # two dense halves joined by a few bridges: the cut is the bridges, not the edges at 1
    n = 100
    h = 50
    edges = simple(rng, n, 990, lambda a, b: (a <= h) != (b <= h))
    have = {(min(a, b), max(a, b)) for a, b in edges}
    while len(edges) < 1000:
        a, b = rng.randint(1, h), rng.randint(h + 1, n)
        if (a, b) not in have:
            have.add((a, b))
            edges.append((a, b))
    rng.shuffle(edges)
    tests.append(fmt(n, edges))
    tests.append(fmt(500, simple(rng, 500, 1000)))
    tests.append(fmt(60, simple(rng, 60, 1000)))
    tests.append(fmt(400, simple(rng, 400, 300)))  # sparse, maybe already disconnected
    return tests
