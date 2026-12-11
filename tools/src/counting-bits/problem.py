DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Write every integer from `1` to `n` in binary. How many `1` digits do you write in total?

**Input**

A single line with the integer `n`.

**Output**

The total number of one bits in the binary representations of `1, 2, ..., n`.

**Constraints:**

- 1 ≤ n ≤ 10^15
'''

HINTS = [
    'Count the contribution of each bit position separately.',
    'Bit b of the numbers 0, 1, 2, ... repeats a pattern of 2^b zeros followed by 2^b ones.',
]

SAMPLES = [('7\n', '12\n')]


def gen(rng):
    vals = [1, 2, 3, 8, 1023, 1024, 10**15, 2**49, 2**49 - 1, 999999999999999,
            rng.randint(1, 10**6), rng.randint(1, 10**15)]
    return [f'{v}\n' for v in vals]


def solve(inp):
    n = int(inp.split()[0])
    total = 0
    for b in range(51):
        period = 1 << (b + 1)
        m = n + 1
        total += (m // period) * (1 << b) + max(0, m % period - (1 << b))
    return f'{total}\n'
