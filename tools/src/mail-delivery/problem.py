DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
A city has `n` crossings and `m` two-way streets, and the post office is at crossing `1`. Find a route that starts and ends at the post office and walks along every street exactly once.

**Input**

- The first line contains `n` and `m`. The crossings are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a street between crossings `a` and `b`.

No street joins a crossing to itself, and there is at most one street between any two crossings.

**Output**

Print the `m + 1` crossings of the route in order, starting and ending with `1`. If there are several answers, print any of them.

If no such route exists, print `IMPOSSIBLE`.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['An Euler circuit exists iff every crossing has even degree and all streets are connected to crossing 1.',
         'Build it with Hierholzer\'s algorithm using an explicit stack, then check that all m streets were used.']

SAMPLES = [('6 8\n1 2\n1 3\n2 3\n2 4\n2 6\n3 5\n3 6\n4 5\n', '1 2 6 3 2 4 5 3 1\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def eulerian(rng, n, walks, length, extra_nodes=0):
    """Union of random closed walks through node 1 (after relabelling), keeping the graph simple."""
    have = set()
    edges = []
    for _ in range(walks):
        cur = 1
        for step in range(length):
            nxt = rng.randint(1, n) if step < length - 1 else 1
            key = (min(cur, nxt), max(cur, nxt))
            if nxt == cur or key in have:
                continue
            # close the walk only if we can step back to 1 later; simply keep walking
            have.add(key)
            edges.append((cur, nxt))
            cur = nxt
        if cur != 1:
            key = (min(cur, 1), max(cur, 1))
            if key in have:
                # undo the walk's tail until we can close it
                while cur != 1 and (min(cur, 1), max(cur, 1)) in have:
                    a, b = edges.pop()
                    have.discard((min(a, b), max(a, b)))
                    cur = a
            if cur != 1:
                have.add((min(cur, 1), max(cur, 1)))
                edges.append((cur, 1))
    rng.shuffle(edges)
    return fmt(n + extra_nodes, edges)


def gen(rng):
    tests = ['2 1\n1 2\n', '3 3\n1 2\n2 3\n3 1\n',
             '6 6\n1 2\n2 3\n3 1\n4 5\n5 6\n6 4\n',     # even degrees but disconnected
             '5 3\n2 3\n3 4\n4 2\n',                    # post office isolated, other streets exist
             '4 4\n1 2\n2 3\n3 4\n4 2\n']               # odd degrees
    tests += [eulerian(rng, 10, 3, 6), eulerian(rng, 1000, 20, 100, extra_nodes=50)]
    tests.append(eulerian(rng, 500, 10, 60))
    tests.append(eulerian(rng, 1500, 12, 300))
    tests.append(eulerian(rng, 20000, 6, 12000))
    # big graph with exactly two odd vertices
    t = eulerian(rng, 1500, 8, 300)
    lines = t.strip().split('\n')
    n, m = map(int, lines[0].split())
    have = {tuple(sorted(map(int, l.split()))) for l in lines[1:]}
    while True:
        a, b = rng.sample(range(2, n + 1), 2)
        if (min(a, b), max(a, b)) not in have:
            break
    tests.append(f'{n} {m + 1}\n' + '\n'.join(lines[1:]) + f'\n{a} {b}\n')
    return tests
