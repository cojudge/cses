DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
`n` children each choose to visit one of two attractions: Korkeasaari or Linnanmäki. There are `m` wishes: each wish says two children want to visit the same attraction. Find all possible numbers of children who could visit Korkeasaari over all assignments consistent with every wish (connected groups of wishes must all pick the same attraction).

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains `a b`: children `a` and `b` want the same attraction.

**Output**

Print a string of length `n` whose character at position `i` (1-based) is `1` if exactly `i` children can visit Korkeasaari in some valid assignment, and `0` otherwise.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ m ≤ 10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['Children linked by wishes form connected components, each assigned wholly to one attraction. The achievable totals are exactly the subset sums of the component sizes.']

SAMPLES = [('5 3\n1 2\n2 3\n1 5\n', '10011\n')]


def gen(rng):
    def make(n, edges):
        lines = [f"{n} {len(edges)}"]
        lines += [f"{a} {b}" for a, b in edges]
        return "\n".join(lines) + "\n"

    tests = [
        make(1, []),
        make(5, []),
        make(5, [(1, 2), (2, 3), (3, 4), (4, 5)]),
        make(5, [(1, 2), (2, 3), (1, 5)]),
        make(6, [(1, 2), (3, 4), (5, 6)]),
    ]
    # Random medium graph.
    n, m = 1000, 2000
    edges = [(rng.randint(1, n), rng.randint(1, n)) for _ in range(m)]
    tests.append(make(n, edges))
    # One large test.
    n, m = 20000, 20000
    edges = [(rng.randint(1, n), rng.randint(1, n)) for _ in range(m)]
    tests.append(make(n, edges))
    return tests
