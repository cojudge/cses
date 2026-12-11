DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
A game has `n` rooms and `m` one-way teleporters. Every day you start in room `1` and must reach room `n`. Each teleporter can be used at most once during the whole game. How many days can you play, and which routes should you take?

**Input**

- The first line contains `n` and `m`. The rooms are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from room `a` to room `b`.

No two teleporters have the same start and end rooms.

**Output**

First print `k`, the maximum number of days. Then, for each day, print the number of rooms on that day's route and, on the next line, the rooms in order (starting with `1` and ending with `n`). If there are several answers, print any of them.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ a, b ≤ n
'''

HINTS = ['The answer is the maximum number of edge-disjoint routes: a maximum flow with capacity 1 on every teleporter.',
         'Afterwards, walk from room 1 along teleporters that carry flow, removing each one as it is used, to split the flow into routes.']

SAMPLES = [('6 7\n1 2\n1 3\n2 6\n3 4\n3 5\n4 6\n5 6\n', '2\n3\n1 2 6\n4\n1 3 4 6\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def rand(rng, n, m):
    have = set()
    while len(have) < m:
        a, b = rng.randint(1, n), rng.randint(1, n)
        if a != b:
            have.add((a, b))
    edges = list(have)
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '2 1\n2 1\n', '3 3\n1 2\n2 3\n1 3\n',
             # greedy first route 1-2-3-4 blocks both others unless flow is undone
             '4 5\n1 2\n2 3\n3 4\n1 3\n2 4\n']
    tests += [rand(rng, 10, 30), rand(rng, 100, 600), rand(rng, 500, 1000), rand(rng, 50, 1000)]
    # layered graph with many equal-length routes
    n = 500
    layers = [list(range(2 + 40 * i, 2 + 40 * (i + 1))) for i in range(12)]
    have = set()
    for v in layers[0]:
        have.add((1, v))
    for v in layers[-1]:
        have.add((v, n))
    while len(have) < 1000:
        i = rng.randrange(11)
        have.add((rng.choice(layers[i]), rng.choice(layers[i + 1])))
    edges = list(have)
    rng.shuffle(edges)
    tests.append(fmt(n, edges))
    return tests
