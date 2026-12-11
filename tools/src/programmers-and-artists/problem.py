DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A company wants to hire exactly `a` programmers and `b` artists from `n` applicants. Applicant `i` has programming skill `x[i]` and artistic skill `y[i]`; a hired programmer contributes `x[i]`, a hired artist contributes `y[i]`. Choose disjoint sets of `a` programmers and `b` artists maximizing the total skill sum.

**Input**

- The first line contains `a`, `b`, and `n`.
- Then there are `n` lines, each with two integers `x` and `y`: the applicant's programming and artistic skills.

**Output**

- Print the maximum total skill sum.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ a, b ≤ n
- a + b ≤ n
- 1 ≤ x[i], y[i] ≤ 10^9
'''

HINTS = ['Sort by the difference x − y. For a split point, the best programmers come from one side and the best artists from the other; prefix/suffix top-k sums make every split O(log n) with heaps.']

SAMPLES = [('2 1 4\n3 7\n9 8\n1 5\n4 2\n', '20\n')]


def gen(rng):
    def make(a, b, people):
        lines = [f"{a} {b} {len(people)}"]
        for x, y in people:
            lines.append(f"{x} {y}")
        return '\n'.join(lines) + "\n"

    tests = [
        make(2, 1, [(3, 7), (9, 8), (1, 5), (4, 2)]),
        make(1, 1, [(100, 99), (99, 1)]),
        make(0, 0, [(5, 5)]),
        make(1, 0, [(1, 100), (50, 1)]),
        make(0, 2, [(100, 3), (1, 50), (2, 60)]),
        make(3, 3, [(rng.randint(1, 100), rng.randint(1, 100)) for _ in range(20)]),
        make(1000, 500, [(rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)) for _ in range(5000)]),
    ]
    # One large test.
    tests.append(make(1000, 1000, [(rng.randint(1, 1000), rng.randint(1, 1000)) for _ in range(60000)]))
    return tests
