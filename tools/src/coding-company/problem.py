DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A company has `n` coders with skill levels `t[1], ..., t[n]`. Partition the coders into teams (every coder in exactly one team). The penalty of a team is the difference between the highest and lowest skill in it. Count the partitions whose total penalty is at most `x`, modulo `1,000,000,007`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `t[1], ..., t[n]`.

**Output**

- Print the number of valid partitions modulo `1,000,000,007`.

**Constraints:**

- 1 ≤ n ≤ 100
- 0 ≤ x ≤ 5000
- 0 ≤ t[i] ≤ 100
'''

HINTS = ['Sort by skill and insert coders one by one. The state tracks how many already-open teams are still waiting for their best coder, and each new best coder closes a team paying the skill gap.']

SAMPLES = [('3 2\n2 5 3\n', '3\n')]


def gen(rng):
    def make(n, x, ts):
        return f"{n} {x}\n" + ' '.join(map(str, ts)) + "\n"

    tests = [
        make(3, 2, [2, 5, 3]),
        make(1, 0, [42]),
        make(5, 0, [7, 7, 7, 7, 7]),
        make(6, 100, [0, 10, 20, 30, 40, 50]),
        make(20, 50, [rng.randint(0, 100) for _ in range(20)]),
        make(100, 5000, [rng.randint(0, 100) for _ in range(100)]),
    ]
    # One maximum-size test (same shape, tighter budget).
    tests.append(make(100, 2500, [rng.randint(0, 100) for _ in range(100)]))
    return tests
