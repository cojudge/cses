DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` courses with prerequisites of the form "course `a` must be completed before course `b`". A valid schedule is an ordering of all courses that respects every prerequisite, and at least one valid schedule exists.

Among all valid schedules, choose one that completes course `1` as early as possible. Subject to that, it should complete course `2` as early as possible, and so on: in other words, the position of course `1` in the order is minimized first, then the position of course `2`, and so on.

**Input**

- The first line contains `n` and `m`: the number of courses and prerequisites.
- Each of the next `m` lines contains two integers `a` and `b`: course `a` must be completed before course `b`.

**Output**

Print the chosen order of all `n` courses as integers separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Build the order from the last position backwards: the course placed last can be any course with no remaining successors.',
         'To keep small-numbered courses early, always place the largest-numbered available sink last (a max-heap in reverse Kahn).']

SAMPLES = [('4 2\n2 1\n2 3\n', '2 1 3 4\n')]


def gen(rng):
    def fmt(n, edges):
        return f'{n} {len(edges)}\n' + ''.join(f'{a} {b}\n' for a, b in edges)

    def random_dag(n, m):
        order = list(range(1, n + 1))
        rng.shuffle(order)
        edges = set()
        while len(edges) < m:
            i = rng.randint(0, n - 2)
            j = rng.randint(i + 1, n - 1)
            edges.add((order[i], order[j]))
        return sorted(edges)

    return [
        fmt(4, [(3, 1)]),
        fmt(10, [(i + 1, i) for i in range(1, 10)]),
        fmt(4, [(1, 2), (1, 3), (2, 4), (3, 4)]),
        fmt(10, [(i, 1) for i in range(2, 11)]),
        fmt(1000, random_dag(1000, 3000)),
        fmt(80000, random_dag(80000, 160000)),
    ]
