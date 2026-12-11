DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities. You are given `m` requests `(a, b)` meaning that travel from city `a` to city `b` must be possible. You may add one-way flight connections between any ordered pairs of distinct cities. Find the minimum number of flight connections that fulfils all requests. A request from a city to itself needs no flight.

**Input**

- The first line contains `n` and `m`: the number of cities and requests.
- Each of the next `m` lines contains two integers `a` and `b`: a request that there must be a route from `a` to `b`. Every request pair is unique.

**Output**

Print one integer: the minimum number of flight connections.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Contract strongly connected components of the request graph: a component of size s > 1 needs s flights arranged in a directed cycle.',
         'Between components, keep only cover edges of the condensation DAG (edges not implied by a longer alternative path); reverse-topological bitsets decide which edges those are.']

SAMPLES = [('4 5\n1 2\n2 3\n2 4\n3 1\n3 4\n', '4\n')]


def gen(rng):
    def fmt(n, requests):
        return f'{n} {len(requests)}\n' + ''.join(f'{a} {b}\n' for a, b in requests)

    def random_requests(n, m):
        requests = set()
        while len(requests) < m:
            a = rng.randint(1, n)
            b = rng.randint(1, n)
            if a != b:
                requests.add((a, b))
        return sorted(requests)

    def layered(layers, width):
        def node(layer, idx):
            return layer * width + idx + 1

        edges = []
        for layer in range(layers - 1):
            for idx in range(width):
                edges.append((node(layer, idx), node(layer + 1, idx)))
                if idx + 1 < width:
                    edges.append((node(layer, idx), node(layer + 1, idx + 1)))
        return edges

    two_sccs = [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4),
                (1, 4), (2, 5), (3, 6)]

    return [
        fmt(1, [(1, 1)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)]),
        fmt(10, [(i, j) for i in range(1, 11) for j in range(i + 1, 11)]),
        fmt(4, [(1, 2), (1, 3), (2, 4), (3, 4)]),
        fmt(10, [(i, i + 1) for i in range(1, 10)] + [(10, 1)]),
        fmt(6, two_sccs),
        fmt(1000, random_requests(1000, 3000)),
        fmt(20000, layered(250, 80)),
    ]
