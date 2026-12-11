DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` players, numbered `1, ..., n`. Player `i` wants to play exactly `x[i]` games, and each pair of players can play at most one game (no player plays against themselves). Determine a set of games meeting everyone's request exactly, if one exists. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

First print `k`, the number of games. Then print `k` lines, each with two player numbers forming a game. If no such set of games exists, print `IMPOSSIBLE` instead.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ x[i] (a value larger than `n-1` simply makes the task impossible)
- the sum of all `x[i]` is at most 2·10^5
'''

HINTS = ['This is the graphic-sequence problem: repeatedly take a player with the largest remaining wish and connect them to the players with the largest remaining wishes (Havel-Hakimi).']

SAMPLES = [('5\n1 3 2 0 2\n', '4\n1 2\n2 3\n2 5\n3 5\n')]


def gen(rng):
    def from_edges(n, edges):
        deg = [0] * n
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        return f"{n}\n" + ' '.join(map(str, deg)) + "\n"

    def random_graph(n, m):
        edges = set()
        while len(edges) < m:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u != v:
                edges.add((min(u, v), max(u, v)))
        return from_edges(n, sorted(edges))

    tests = [
        '1\n0\n',
        '1\n1\n',
        '2\n1 1\n',
        '2\n1 0\n',
        '5\n1 3 2 0 2\n',
        '5\n0 0 0 0 0\n',
        '3\n2 2 0\n',          # impossible: two players want 2 games each with only each other and a player wanting none
        '4\n3 3 3 1\n',        # impossible
        from_edges(10, [(i, (i + 1) % 10) for i in range(10)]),  # a cycle
        from_edges(20, [(0, i) for i in range(1, 20)]),          # a star
        from_edges(15, [(i, j) for i in range(15) for j in range(i + 1, 15)]),  # complete graph
    ]
    tests.append(random_graph(1000, 2000))
    tests.append(random_graph(30000, 60000))
    return tests
