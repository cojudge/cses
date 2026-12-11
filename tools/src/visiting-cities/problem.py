DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You travel from city `1` to city `n` along directed flights with prices, always taking a minimum-price route. Determine which cities are visited by *every* minimum-price route from `1` to `n` (a route exists).

**Input**

- The first line contains `n` and `m`: the number of cities and flights.
- Each of the next `m` lines contains three integers `a b c`: a flight from `a` to `b` with price `c`.

**Output**

First print `k`, the number of cities that appear on every minimum-price route. Then print those `k` cities in increasing order, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
'''

HINTS = ['Run Dijkstra from 1 and from n on the reversed graph; a vertex or edge lies on some shortest route exactly when the distance sums match the optimum.',
         'In that shortest-path DAG, certainly-visited cities are the dominators of n that also postdominate 1.']

SAMPLES = [('5 6\n1 2 3\n1 3 4\n2 3 1\n2 4 5\n3 4 1\n4 5 8\n', '4\n1 3 4 5\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b} {c}\n' for a, b, c in edges)

    def random_graph(n, m, max_w):
        edges = {(i, i + 1) for i in range(1, n)}
        weighted = {(a, b): rng.randint(1, max_w) for a, b in edges}
        ordered = [(a, b, weighted[(a, b)]) for a, b in sorted(weighted)]
        seen = set(edges)
        while len(ordered) < m:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a != b and (a, b) not in seen:
                seen.add((a, b))
                ordered.append((a, b, rng.randint(1, max_w)))
        rng.shuffle(ordered)
        return ordered

    return [
        fmt(2, [(1, 2, 5)]),
        fmt(4, [(1, 2, 1), (1, 3, 1), (2, 4, 1), (3, 4, 1)]),
        fmt(4, [(1, 2, 1), (2, 4, 1), (1, 3, 50), (3, 4, 1), (1, 4, 100)]),
        fmt(1000, random_graph(1000, 3000, 1000)),
        fmt(12000, random_graph(12000, 20000, 1000)),
    ]
