DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
You are given a simple undirected graph with `n` nodes and `m` edges. Colour every node using as few colours as possible so that the two endpoints of every edge get different colours.

**Input**

- The first line contains `n` and `m`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: an edge between nodes `a` and `b`.

**Output**

First print `k`, the minimum number of colours. Then print `n` integers `c[1], ..., c[n]` with `1 ≤ c[i] ≤ k`: the colour of each node. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 16
- 0 ≤ m ≤ n(n−1)/2
'''

HINTS = ['Each colour class is an independent set, so we need the fewest independent sets covering all nodes.',
         'Dynamic programming over subsets: best[S] = 1 + min best[S \\ I] over independent sets I ⊆ S that contain the lowest node of S. Enumerating submasks costs O(3^n).']

SAMPLES = [('4 4\n1 2\n2 3\n3 4\n4 1\n', '2\n1 2 1 2\n')]


def fmt(n, edges):
    return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)


def rand(rng, n, p):
    return fmt(n, [(a, b) for a in range(1, n + 1) for b in range(a + 1, n + 1) if rng.random() < p])


def gen(rng):
    tests = ['1 0\n', '2 1\n1 2\n', '3 0\n', fmt(5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]),
             fmt(16, [(a, b) for a in range(1, 17) for b in range(a + 1, 17)])]
    # crown graph listed so that greedy colouring in node order needs 8 colours (optimum 2)
    crown = [(2 * i + 1, 2 * j + 2) for i in range(8) for j in range(8) if i != j]
    tests.append(fmt(16, [(min(a, b), max(a, b)) for a, b in crown]))
    tests += [rand(rng, 8, 0.5), rand(rng, 12, 0.4), rand(rng, 16, 0.3), rand(rng, 16, 0.5), rand(rng, 16, 0.7), rand(rng, 16, 0.9)]
    return tests
