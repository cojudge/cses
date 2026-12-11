DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
An undirected graph has `n` nodes and initially `m` edges. Then `k` events happen, each of one of two kinds:

- `1 a b`: a new edge is added between nodes `a` and `b`;
- `2 a b`: the existing edge between nodes `a` and `b` is removed.

Report the number of connected components before the first event and after every event.

**Input**

- The first line contains `n`, `m` and `k`. The nodes are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: an initial edge. There is at most one edge between any pair of nodes.
- Each of the next `k` lines contains an event `t a b`.

An edge is only added between nodes that are not currently joined by an edge, and only existing edges are removed.

**Output**

Print `k + 1` integers: the number of components initially and after each event.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m, k ≤ 10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Work offline: each edge is present during some time intervals. Insert every interval into a segment tree over time, covering O(log k) nodes.',
         'Traverse the segment tree with a union-find that supports undo (union by size, no path compression): apply a node\'s edges on entry and roll them back on exit; a leaf gives the answer for that moment.']

SAMPLES = [('5 3 3\n1 4\n2 3\n3 5\n1 2 5\n2 3 5\n1 1 2\n', '2 2 2 1\n')]


def case(rng, n, m, k, tree_like=False):
    present = set()
    init = []
    while len(init) < m:
        if tree_like:
            b = rng.randint(2, n)
            a = rng.randint(max(1, b - 3), b - 1)
        else:
            a, b = rng.sample(range(1, n + 1), 2)
        e = (min(a, b), max(a, b))
        if e in present or a == b:
            continue
        present.add(e)
        init.append(e)
    alive = list(present)
    events = []
    for _ in range(k):
        if alive and (rng.random() < 0.5 or len(alive) >= n * (n - 1) // 2):
            i = rng.randrange(len(alive))
            alive[i], alive[-1] = alive[-1], alive[i]
            a, b = alive.pop()
            present.discard((a, b))
            events.append(f'2 {a} {b}' if rng.random() < 0.5 else f'2 {b} {a}')
        else:
            while True:
                if tree_like:
                    b = rng.randint(2, n)
                    a = rng.randint(max(1, b - 3), b - 1)
                else:
                    a, b = rng.sample(range(1, n + 1), 2)
                e = (min(a, b), max(a, b))
                if e not in present and a != b:
                    break
            present.add(e)
            alive.append(e)
            events.append(f'1 {a} {b}')
    return f'{n} {m} {k}\n' + ''.join(f'{a} {b}\n' for a, b in init) + '\n'.join(events) + '\n'


def gen(rng):
    return ['2 1 2\n1 2\n2 1 2\n1 2 1\n', case(rng, 4, 2, 10), case(rng, 10, 8, 40, tree_like=True),
            case(rng, 100, 150, 1000), case(rng, 1000, 900, 3000, tree_like=True),
            case(rng, 14000, 10000, 9000, tree_like=True)]
