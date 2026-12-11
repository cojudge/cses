DIFFICULTY = 'Easy'
COMPARE = 'checker'

STATEMENT = '''
You must complete `n` courses. There are `m` requirements of the form "course `a` must be completed before course `b`". Find an order in which all courses can be completed.

**Input**

- The first line contains `n` and `m`. The courses are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: course `a` must come before course `b`.

**Output**

Print all `n` courses in a valid order. If there are several answers, print any of them.

If no valid order exists, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['This is a topological sort. Repeatedly take a course with no remaining prerequisites (Kahn\'s algorithm).',
         'If some courses are never freed, the requirements contain a cycle.']

SAMPLES = [('5 3\n1 2\n3 1\n4 5\n', '3 4 1 5 2\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def dag(rng, n, m, cycle=False):
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = []
    for _ in range(m):
        i, j = sorted(rng.sample(range(n), 2))
        edges.append((perm[i], perm[j]))
    if cycle:
        i = rng.randrange(n - 50)
        edges.append((perm[i + 50], perm[i]))
        edges += [(perm[t], perm[t + 1]) for t in range(i, i + 50)]
    rng.shuffle(edges)
    return fmt(n, edges)


def gen(rng):
    tests = ['1 1\n1 1\n', '2 1\n2 1\n', '2 2\n1 2\n2 1\n', '3 2\n1 2\n1 2\n']
    tests += [dag(rng, 10, 15), dag(rng, 600, 1800, cycle=True), dag(rng, 1500, 2000)]
    n = 40000
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    chain = [(perm[i], perm[i + 1]) for i in range(n - 1)]
    rng.shuffle(chain)
    tests.append(fmt(n, chain))  # unique order
    tests.append(dag(rng, 2000, 4000))
    tests.append(dag(rng, 1500, 3000, cycle=True))
    return tests
