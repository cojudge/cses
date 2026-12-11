DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
A game has `n` levels joined by `m` one-way teleporters, and the teleporters contain no directed cycle. You start at level `1` and win when you reach level `n`. In how many different ways (sequences of teleporters) can you get from level `1` to level `n`?

**Input**

- The first line contains `n` and `m`. The levels are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from level `a` to level `b`.

**Output**

Print the number of ways modulo `10^9+7`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Process levels in topological order; the number of ways to reach a level is the sum over its incoming teleporters.']

SAMPLES = [('4 5\n1 2\n2 4\n1 3\n3 4\n1 4\n', '3\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def dag(rng, n, m, span=None):
    mid = list(range(2, n))
    rng.shuffle(mid)
    order = [1] + mid + [n]
    edges = []
    for _ in range(m):
        i = rng.randrange(n - 1)
        j = rng.randint(i + 1, min(n - 1, i + span)) if span else rng.randint(i + 1, n - 1)
        edges.append((order[i], order[j]))
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '2 1\n2 1\n', '3 2\n2 1\n2 3\n',
             '2 3\n1 2\n1 2\n1 2\n']  # parallel teleporters are different ways
    # ladder: two parallel edges per step -> 2^k ways (needs the modulus)
    k = 1000
    tests.append(fmt(k + 1, [(i, i + 1) for i in range(1, k + 1) for _ in range(2)]))
    tests += [dag(rng, 10, 20), dag(rng, 1000, 3000, span=10), dag(rng, 2000, 4000, span=4)]
    tests.append(fmt(80000, [(i, i + 1) for i in range(1, 80000)]))
    return tests
