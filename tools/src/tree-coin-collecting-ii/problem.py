DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a tree with `n` nodes, and some nodes contain a coin (at least one does). Answer `q` queries: what is the length (number of edges) of a shortest walk that starts at node `a`, ends at node `b`, and visits every node that has a coin? Nodes and edges may be visited several times.

**Input**

- The first line contains `n` and `q`. The nodes are numbered `1, 2, ..., n`.
- The second line contains `n` integers `c[1], ..., c[n]`: `c[i] = 1` if node `i` has a coin, otherwise `0`.
- Each of the next `n − 1` lines contains two integers `a` and `b`: an edge of the tree.
- Each of the next `q` lines contains two integers `a` and `b`: a query.

**Output**

For each query, print the length of the shortest walk.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
- at least one node has a coin
'''

HINTS = ['A walk from a to b that must visit a set of nodes uses every edge of their smallest connecting subtree T\' twice, except the edges on the a–b path, which are used once: the answer is 2·|edges of T\'| − dist(a, b).',
         'Let T be the subtree spanned by the coins. a and b join T at their nearest T-nodes; T\' is T plus these two branches, which overlap only when both attach at the same node.']

SAMPLES = [('5 4\n1 0 0 1 0\n2 4\n2 3\n1 3\n3 5\n1 5\n3 2\n4 4\n5 5\n', '6\n5\n6\n8\n')]


def case(rng, n, q, p, shape='random'):
    coins = [1 if rng.random() < p else 0 for _ in range(n)]
    if not any(coins):
        coins[rng.randrange(n)] = 1
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = []
    for i in range(1, n):
        j = i - 1 if shape == 'path' else rng.randrange(max(0, i - 30), i)
        edges.append((perm[i], perm[j]))
    edges.sort()  # line order is irrelevant; sorted lines compress better
    qs = sorted((rng.randint(1, n), rng.randint(1, n)) for _ in range(q))
    return (f'{n} {q}\n' + ' '.join(map(str, coins)) + '\n' + ''.join(f'{a} {b}\n' for a, b in edges)
            + ''.join(f'{a} {b}\n' for a, b in qs))


def gen(rng):
    return ['1 1\n1\n1 1\n', '2 3\n0 1\n1 2\n1 1\n1 2\n2 2\n', case(rng, 8, 30, 0.3), case(rng, 15, 60, 0.1),
            case(rng, 1000, 1000, 0.01), case(rng, 1000, 1000, 0.002, 'path'),
            case(rng, 30000, 30000, 0.0001)]
