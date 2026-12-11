DIFFICULTY = 'Easy'
COMPARE = 'checker'

STATEMENT = '''
A network has `n` computers and `m` two-way connections between pairs of them. Computer `1` wants to send a message to computer `n`.

Decide whether this is possible and, if so, find a route that passes through as few computers as possible.

**Input**

- The first line contains `n` and `m`. The computers are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a connection between computers `a` and `b`.

No connection joins a computer to itself, and there is at most one connection between any pair of computers.

**Output**

If a route exists, print `k`, the minimum number of computers on a route (including both endpoints), and then the `k` computers of such a route in order, starting with `1` and ending with `n`. If there are several answers, print any of them.

If there is no route, print `IMPOSSIBLE`.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['All connections have the same cost, so BFS from computer 1 finds the shortest route.',
         'Store the parent of every computer when it is discovered and follow parents back from n.']

SAMPLES = [('5 5\n1 2\n1 3\n1 4\n2 3\n5 4\n', '3\n1 4 5\n')]


def edges_str(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def rand_edges(rng, n, m, forbid=None):
    edges = set()
    while len(edges) < m:
        a, b = rng.sample(range(1, n + 1), 2)
        if (b, a) in edges or (a, b) in edges or (forbid and forbid(a, b)):
            continue
        edges.add((a, b))
    return list(edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '3 1\n1 2\n', '4 3\n1 3\n3 2\n2 4\n']
    tests.append(edges_str(10, rand_edges(rng, 10, 12)))
    tests.append(edges_str(1000, rand_edges(rng, 1000, 1100)))
    # 1 and n in different halves: impossible
    h = 1000
    tests.append(edges_str(2000, rand_edges(rng, 2000, 2000, lambda a, b: (a <= h) != (b <= h))))
    # long path with shortcuts
    n = 40000
    perm = list(range(2, n))
    rng.shuffle(perm)
    order = [1] + perm + [n]
    edges = [(order[i], order[i + 1]) for i in range(n - 1)]
    have = set(edges)
    while len(edges) < 55000:
        i = rng.randrange(n - 1)
        j = min(n - 1, i + rng.randint(2, 50))
        e = (order[i], order[j])
        if e not in have:
            have.add(e)
            edges.append(e)
    rng.shuffle(edges)
    tests.append(edges_str(n, edges))
    tests.append(edges_str(2000, rand_edges(rng, 2000, 2400)))
    return tests
