DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are two containers with volumes `a` and `b`. Operations fill a container, empty a container, or pour water from one container into the other until the source is empty or the destination is full. Starting from two empty containers, the goal is to have exactly `x` units of water in container A. Determine, for each test case, whether this is possible.

**Input**

- The first line contains `n`, the number of test cases.
- Each of the following `n` lines contains `a`, `b`, and `x`.

**Output**

- For each test case print `YES` if the goal is reachable and `NO` otherwise.

**Constraints:**

- 1 ≤ n ≤ 1000
- 1 ≤ a, b, x ≤ 10^9
'''

HINTS = ['Every reachable amount is a multiple of gcd(a, b), and conversely Bézout\'s identity lets the extended Euclidean algorithm produce any such multiple. Also need x ≤ a.']

SAMPLES = [('7\n5 3 4\n1 1 1\n1 1 2\n2 2 1\n123 456 42\n1000 999 123\n1000 998 123\n', 'YES\nYES\nNO\nNO\nYES\nYES\nNO\n')]


def gen(rng):
    def make(cases):
        lines = [str(len(cases))]
        for a, b, x in cases:
            lines.append(f"{a} {b} {x}")
        return '\n'.join(lines) + "\n"

    tests = [
        make([(5, 3, 4), (1, 1, 1), (1, 1, 2), (2, 2, 1), (123, 456, 42), (1000, 999, 123), (1000, 998, 123)]),
        make([(10 ** 9, 10 ** 9, 10 ** 9), (10 ** 9, 10 ** 9 - 1, 1), (6, 10, 4), (6, 10, 3)]),
        make([(rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)) for _ in range(50)]),
    ]
    # One maximum-size test.
    tests.append(make([
        (rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)) for _ in range(1000)
    ]))
    return tests


def solve(inp):
    data = list(map(int, inp.split()))
    if not data:
        return ''
    n = data[0]
    out = []
    idx = 1
    for _ in range(n):
        a, b, x = data[idx], data[idx + 1], data[idx + 2]
        idx += 3
        g = 0
        u, v = a, b
        while v:
            u, v = v, u % v
        g = u
        out.append('YES' if (x <= a and x % g == 0) else 'NO')
    return '\n'.join(out) + "\n"
