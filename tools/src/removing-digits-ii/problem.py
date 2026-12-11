DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a positive integer `n`, on each step you may subtract any positive one-digit number that appears in the current decimal representation of the number. What is the minimum number of steps needed to reach `0`?

**Input**

- The only input line contains `n`.

**Output**

Print the minimum number of steps.

**Constraints:**

- 1 ≤ n ≤ 10^18
'''

HINTS = ['Subtracting the largest digit present is always optimal. To count those steps fast for huge n, process the number by digit blocks: a recursive helper reduces a block while a floor digit from higher places is given, memoising on (remaining suffix, digits left, floor).']

SAMPLES = [('27\n', '5\n')]


def gen(rng):
    tests = [f'{n}\n' for n in (1, 9, 10, 27, 99, 100, 1000, 123456789)]
    for _ in range(3):
        tests.append(f'{rng.randint(1, 10 ** 18)}\n')
    # Maximum-size tests.
    tests.append('1000000000000000000\n')
    tests.append('999999999999999999\n')
    return tests


def solve(inp):
    from functools import lru_cache

    n = int(inp.split()[0])

    # process(y, p, f): greedily subtract max(f, max digit of the
    # p-digit block y) until y < 0 (if f > 0) or y == 0 (if f == 0).
    # Returns (steps, overshoot), where overshoot is how far below
    # zero y ended (0 when it landed exactly on zero).
    @lru_cache(maxsize=None)
    def process(y, p, f):
        if p == 0:
            return (0, 0) if f == 0 else (1, f)
        if p == 1:
            steps = 0
            v = y
            while True:
                if v == 0 and f == 0:
                    return (steps, 0)
                v -= max(f, v)
                steps += 1
                if v < 0:
                    return (steps, -v)
        lead = 10 ** (p - 1)
        cur_digit = y // lead
        suffix = y % lead
        total = 0
        while True:
            eff = max(f, cur_digit)
            steps_sub, over = process(suffix, p - 1, eff)
            total += steps_sub
            if over == 0:
                return (total, 0)
            if cur_digit == 0:
                return (total, over)
            cur_digit -= 1
            suffix = lead - over

    return f"{process(n, len(str(n)), 0)[0]}\n"
