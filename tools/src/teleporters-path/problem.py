DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
A game has `n` levels and `m` one-way teleporters. You win by travelling from level `1` to level `n` using every teleporter exactly once. Find such a journey.

**Input**

- The first line contains `n` and `m`. The levels are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from level `a` to level `b`.

No pair `(a, b)` appears twice.

**Output**

Print the `m + 1` levels you visit, in order, starting with `1` and ending with `n`. If there are several answers, print any of them.

If it is impossible, print `IMPOSSIBLE`.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['A directed Euler path from 1 to n needs out(1) = in(1) + 1, in(n) = out(n) + 1 and in = out everywhere else.',
         'Run Hierholzer from level 1 and check that the result uses all m teleporters.']

SAMPLES = [('5 6\n1 2\n1 3\n2 4\n2 5\n3 1\n4 2\n', '1 3 1 2 4 2 5\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def euler_path(rng, n, m):
    """Random walk from 1 that ends at n without repeating a teleporter."""
    have = set()
    edges = []
    cur = 1
    tries = 0
    while len(edges) < m - 1 and tries < 50 * m:
        tries += 1
        nxt = rng.randint(1, n)
        if (cur, nxt) in have or nxt == cur:
            continue
        have.add((cur, nxt))
        edges.append((cur, nxt))
        cur = nxt
    if cur != n:
        if (cur, n) in have:
            # find a detour: cur -> x -> n
            while True:
                x = rng.randint(2, n - 1)
                if x != cur and (cur, x) not in have and (x, n) not in have:
                    edges += [(cur, x), (x, n)]
                    break
        else:
            edges.append((cur, n))
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '2 1\n2 1\n', '3 2\n1 3\n3 1\n',
             '4 4\n1 4\n2 3\n3 2\n2 2\n',            # degrees fine but a separate cycle exists
             '3 3\n1 2\n2 3\n1 3\n',
             '3 3\n1 2\n2 1\n1 3\n']
    tests += [euler_path(rng, 10, 20), euler_path(rng, 1000, 3000), euler_path(rng, 1200, 2400)]
    tests.append(euler_path(rng, 20000, 26000))
    return tests
