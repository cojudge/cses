DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
`n` children sit around a round table. Child `i` currently has `a[i]` units of food and wants `b[i]` units; the total food is the same before and after. In one step a child may give one unit of food to a neighbour (left or right on the cycle). What is the minimum total number of steps needed so that everyone ends with their desired amount?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]` (with the same total sum as the `a` values).

**Output**

Print the minimum number of steps.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ a[i], b[i] ≤ 10^6
- the sums of `a` and `b` are equal
'''

HINTS = ['Let d[i] = a[i] - b[i] and let C be the net flow across the last edge. Flows across the other edges are C plus prefix sums of d; minimise the sum of absolute flows by choosing C as minus a median of the prefix sums.']

SAMPLES = [('3\n3 5 0\n2 4 2\n', '2\n')]


def gen(rng):
    def make(a, b):
        return f"{len(a)}\n" + ' '.join(map(str, a)) + "\n" + ' '.join(map(str, b)) + "\n"

    def transferred(a, steps):
        b = a[:]
        for _ in range(steps):
            donor = rng.randrange(len(b))
            if b[donor] == 0:
                continue
            receiver = rng.randrange(len(b))
            b[donor] -= 1
            b[receiver] += 1
        return b

    tests = [
        make([3, 5, 0], [2, 4, 2]),
        make([7], [7]),
        make([0, 10, 0, 0], [10, 0, 0, 0]),
        make([5, 5, 5], [5, 5, 5]),
        make([0, 0, 6], [6, 0, 0]),
    ]
    for n, steps in ((10, 50), (100, 500)):
        a = [rng.randint(0, 10) for _ in range(n)]
        tests.append(make(a, transferred(a, steps)))
    # One large test.
    n = 150000
    a = [rng.randint(0, 100) for _ in range(n)]
    tests.append(make(a, transferred(a, 150000)))
    return tests


def solve(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = data[1:1 + n]
    b = data[1 + n:1 + 2 * n]
    prefs = []
    running = 0
    for i in range(n):
        running += a[i] - b[i]
        prefs.append(running)
    median = sorted(prefs)[n // 2]
    return f'{sum(abs(p - median) for p in prefs)}\n'
