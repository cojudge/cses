DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
A game has `n` rooms and `m` one-way teleporters. On each of `k` days you start in room `1` and must reach room `n`. Every teleporter can be used at most once during the whole game, and each use costs one coin.

What is the minimum total number of coins needed to play exactly `k` days, and which routes achieve it?

**Input**

- The first line contains `n`, `m` and `k`. The rooms are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a teleporter from room `a` to room `b`.

No two teleporters have the same start and end rooms.

**Output**

First print the minimum number of coins. Then, for each day, print the number of rooms on that day's route and, on the next line, the rooms in order (starting with `1` and ending with `n`). If there are several answers, print any of them.

If it is impossible to play `k` days, print only `-1`.

**Constraints:**

- 2 ≤ n ≤ 500
- 1 ≤ m ≤ 1000
- 1 ≤ k ≤ n − 1
- 1 ≤ a, b ≤ n
'''

HINTS = ['This is a minimum-cost flow of value k with capacity 1 and cost 1 on every teleporter.',
         'After the flow is found, split it into k routes by walking from room 1 along teleporters that carry flow, removing each one as it is used.']

SAMPLES = [('8 10 2\n1 2\n1 3\n2 5\n2 4\n3 5\n3 6\n4 8\n5 8\n6 7\n7 8\n', '6\n4\n1 2 4 8\n4\n1 3 5 8\n')]


def fmt(n, k, edges):
    return f'{n} {len(edges)} {k}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def rand(rng, n, m, k):
    have = set()
    while len(have) < m:
        a, b = rng.randint(1, n), rng.randint(1, n)
        if a != b:
            have.add((a, b))
    edges = list(have)
    rng.shuffle(edges)
    return fmt(n, k, edges)


def gen(rng):
    tests = ['2 1 1\n1 2\n', '3 2 2\n1 2\n2 3\n', '3 3 2\n1 2\n2 3\n1 3\n',
             fmt(4, 2, [(1, 2), (2, 3), (3, 4), (1, 3), (2, 4)]),
             # a greedy first route 1-2-3-6 blocks both others; the optimum is 1-4-3-6 and 1-2-5-6
             fmt(6, 2, [(1, 2), (2, 3), (3, 6), (1, 4), (4, 3), (2, 5), (5, 6)]),
             fmt(6, 1, [(1, 2), (2, 3), (3, 6), (1, 4), (4, 3), (2, 5), (5, 6)])]
    tests += [rand(rng, 10, 30, 3), rand(rng, 50, 300, 8), rand(rng, 500, 1000, 3), rand(rng, 100, 1000, 20)]
    n = 500
    layers = [list(range(2 + 40 * i, 2 + 40 * (i + 1))) for i in range(12)]
    have = {(1, v) for v in layers[0]} | {(v, n) for v in layers[-1]}
    while len(have) < 1000:
        i = rng.randrange(11)
        have.add((rng.choice(layers[i]), rng.choice(layers[i + 1])))
    edges = list(have)
    rng.shuffle(edges)
    tests.append(fmt(n, 25, edges))
    tests.append(fmt(n, 400, edges))   # far too many days: -1
    return tests
