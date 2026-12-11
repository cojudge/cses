DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
A game has `n` rooms and `m` one-way tunnels. Room `i` contains `k[i]` coins. You may start in any room, walk through tunnels as long as you like and stop in any room; the coins of a room are collected the first time you enter it. What is the maximum number of coins you can collect?

**Input**

- The first line contains `n` and `m`. The rooms are numbered `1, 2, ..., n`.
- The second line contains `n` integers `k[1], ..., k[n]`.
- Each of the next `m` lines contains two integers `a` and `b`: a tunnel from room `a` to room `b`.

**Output**

Print the maximum number of coins.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ k[i] ≤ 10^9
- 1 ≤ a, b ≤ n
'''

HINTS = ['Inside a strongly connected component you can collect every coin, so contract each component into one node worth its total.',
         'The contracted graph is a DAG; find its maximum-weight path with DP in topological order.']

SAMPLES = [('4 4\n4 5 2 7\n1 2\n2 1\n1 3\n2 4\n', '16\n')]


def fmt(coins, edges):
    return (f'{len(coins)} {len(edges)}\n' + ' '.join(map(str, coins)) + '\n'
            + ''.join(f'{a} {b}\n' for a, b in edges))


def clustered(rng, n, m, k, cmax):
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
    return fmt([rng.randint(1, cmax) for _ in range(n)], edges)


def gen(rng):
    tests = ['1 1\n5\n1 1\n', '2 1\n3 4\n2 1\n', '3 1\n10 1 1\n2 3\n']
    tests += [clustered(rng, 10, 15, 4, 10), clustered(rng, 1000, 3000, 100, 10**9),
              clustered(rng, 800, 1500, 50, 10**9)]
    # long path of rooms with maximal coins: answer about 1.5·10^13
    n = 15000
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    tests.append(fmt([10**9] * n, [(perm[i], perm[i + 1]) for i in range(n - 1)] + [(perm[5], perm[2])]))
    tests.append(clustered(rng, 4000, 8000, 800, 1000))
    return tests
