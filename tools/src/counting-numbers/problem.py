DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Count the integers `x` with `a ≤ x ≤ b` such that no two adjacent digits of `x` are the same. Numbers are written without leading zeros, so e.g. `5` has the single digit `5`, and `0` counts as a one-digit number.

**Input**

- The only input line contains `a` and `b`.

**Output**

Print the number of such integers.

**Constraints:**

- 0 ≤ a ≤ b ≤ 10^18
'''

HINTS = ['Count good numbers up to X with a digit DP over pos / previous digit / tight / started, then answer F(b) - F(a-1). Leading zeros are not digits yet.']

SAMPLES = [('123 321\n', '171\n')]


def gen(rng):
    tests = [
        '0 0\n',
        '0 9\n',
        '10 10\n',
        '11 11\n',
        '11 99\n',
        '123 321\n',
        '0 1000000000000000000\n',
        '1000000000000000000 1000000000000000000\n',
        '999999999999999999 1000000000000000000\n',
        '0 100000000000000000\n',
    ]
    for _ in range(3):
        a = rng.randint(0, 10 ** 18)
        b = rng.randint(a, 10 ** 18)
        tests.append(f'{a} {b}\n')
    # One maximum-size test (the input is tiny; this is the largest range).
    tests.append('1 1000000000000000000\n')
    return tests


def solve(inp):
    a, b = map(int, inp.split()[:2])

    def count_upto(x):
        if x < 0:
            return 0
        digits = [int(ch) for ch in str(x)]
        # states[(tight, prev, started)] = number of ways for the prefix
        # processed so far; prev = 10 means "no digit placed yet".
        states = {(True, 10, False): 1}
        for limit in digits:
            nxt = {}
            for (tight, prev, started), ways in states.items():
                hi = limit if tight else 9
                for d in range(hi + 1):
                    nstarted = started or d != 0
                    if nstarted and started and d == prev:
                        continue
                    nprev = d if nstarted else 10
                    ntight = tight and d == hi and d == limit
                    key = (ntight, nprev, nstarted)
                    nxt[key] = nxt.get(key, 0) + ways
            states = nxt
        return sum(states.values())

    return f'{count_upto(b) - count_upto(a - 1)}\n'
