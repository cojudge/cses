DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
A game has `n` rooms and `m` one-way tunnels. Walking through a tunnel changes your score by some amount `x`, which may be positive or negative. Tunnels can be used any number of times. Your score starts at 0.

Walk from room `1` to room `n`. What is the largest score you can finish with?

**Input**

- The first line contains `n` and `m`. The rooms are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `x`: a tunnel from room `a` to room `b` that adds `x` to your score.

Room `n` can be reached from room `1`.

**Output**

Print the maximum score. If the score can be made arbitrarily large, print `-1`.

**Constraints:**

- 1 ≤ n ≤ 2500
- 1 ≤ m ≤ 5000
- 1 ≤ a, b ≤ n
- -10^9 ≤ x ≤ 10^9
'''

HINTS = ['Negate the scores and look for a shortest path with Bellman–Ford.',
         'A positive cycle only matters if it is reachable from room 1 and can reach room n.']

SAMPLES = [('4 5\n1 2 3\n2 4 -1\n1 3 -2\n3 4 7\n1 4 4\n', '5\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {x}\n' for a, b, x in edges)


def gen(rng):
    tests = ['1 1\n1 1 -5\n',
             '1 1\n1 1 5\n',                                  # positive loop at the target
             '2 1\n1 2 -1000000000\n',
             '3 3\n1 3 1\n2 2 7\n1 2 -3\n',                    # positive cycle that cannot reach n
             '4 4\n1 2 1\n2 4 1\n3 3 5\n3 1 1\n',              # positive cycle not reachable from 1
             '3 4\n1 2 1\n2 1 1\n2 3 -1000000000\n1 3 1\n']    # reachable positive cycle reaching n
    # long chain with large positive weights: answer about 2.5·10^12
    n = 2500
    edges = [(i, i + 1, 10**9) for i in range(1, n)]
    edges += [(rng.randint(1, n), rng.randint(1, n), -10**9) for _ in range(5000 - len(edges))]
    rng.shuffle(edges)
    tests.append(fmt(n, edges))
    # DAG with random weights, edges sorted badly so Bellman-Ford needs many rounds
    def dag(n, m, lo, hi, cyc=None):
        es = [(i, i + 1, rng.randint(lo, hi)) for i in range(1, n)]
        while len(es) < m:
            a, b = sorted(rng.sample(range(1, n + 1), 2))
            es.append((a, b, rng.randint(lo, hi)))
        if cyc:
            es[-1] = cyc
        es.sort(key=lambda e: -e[0])
        return fmt(n, es)
    tests.append(dag(2500, 5000, -10**9, 10**9))
    tests.append(dag(2500, 5000, -10**6, 10**6, cyc=(2400, 100, 10**9)))
    tests.append(dag(50, 120, -100, 100))
    return tests
