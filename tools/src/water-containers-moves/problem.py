DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Two containers have volumes `a` and `b`. Starting with both empty, a move fills a container, empties a container, or pours water from one container into the other until the source is empty or the destination is full. The goal is to have exactly `x` units of water in container A. Find a sequence of moves minimizing the **total amount of water moved** (each FILL or EMPTY counts the amount added or removed, each pour counts the amount poured), or report that it is impossible. If several optimal sequences exist, print any of them.

**Input**

- The only line contains `a`, `b`, and `x`.

**Output**

- If the goal is unreachable, print `-1`.
- Otherwise print `n m`, where `n` is the number of moves and `m` is the total amount of water moved. Then print the `n` moves, one per line: `FILL A`, `FILL B`, `EMPTY A`, `EMPTY B`, `MOVE A B`, or `MOVE B A`. Each move must transfer at least one unit of water.

**Constraints:**

- 1 ≤ a, b, x ≤ 1000
'''

HINTS = ['State = (amount in A, amount in B). Run Dijkstra on this graph where edge weights are the transferred amounts, then reconstruct the path.']

SAMPLES = [('5 3 4\n', '6 19\nFILL A\nMOVE A B\nEMPTY B\nMOVE A B\nFILL A\nMOVE A B\n')]


def gen(rng):
    def make(a, b, x):
        return f"{a} {b} {x}\n"

    tests = [
        make(5, 3, 4),
        make(1, 1, 1),
        make(1, 1, 2),
        make(2, 2, 1),
        make(2, 1, 1),
        make(4, 3, 2),
        make(1000, 999, 1000),
        make(rng.randint(1, 100), rng.randint(1, 100), rng.randint(1, 100)),
    ]
    # One maximum-size test.
    tests.append(make(1000, 1000, rng.randint(1, 1000)))
    return tests
