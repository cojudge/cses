DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
For each query you are given integers `a`, `b` and `c` and must evaluate `a^(b^c)` modulo `1\,000\,000\,007`. Here `0^0` is defined to be `1`.

**Input**

- The first line contains `n`, the number of queries.
- After that, there are `n` lines. Each line contains integers `a`, `b` and `c`.

**Output**

For every query, print `a^(b^c)` modulo `1\,000\,000\,007` on its own line.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 0 ≤ a, b, c ≤ 10^9
'''

HINTS = ['By Fermat\'s little theorem the outer exponent only matters modulo 10^9+6 when a is not divisible by the prime modulus; handle a divisible by the modulus separately.']

SAMPLES = [('3\n3 7 1\n15 2 2\n3 4 5\n', '2187\n50625\n763327764\n')]


def gen(rng):
    tests = [
        '1\n0 0 0\n',
        '3\n0 0 5\n0 5 0\n5 0 0\n',
        '2\n2 2 100\n2 1000000000 1000000000\n',
        '2\n1000000000 1000000000 1000000000\n10 9 9\n',
        '2\n0 0 5\n0 5 0\n',
    ]
    tests.append('200\n' + '\n'.join(
        f'{rng.randint(0, 10)} {rng.randint(0, 10)} {rng.randint(0, 10)}' for _ in range(200)) + '\n')
    tests.append('1000\n' + '\n'.join(
        f'{rng.randint(0, 10**9)} {rng.randint(0, 10**9)} {rng.randint(0, 10**9)}' for _ in range(1000)) + '\n')
    n = 8000
    tests.append(f'{n}\n' + '\n'.join(
        f'{rng.randint(0, 10**6)} {rng.randint(0, 10**6)} {rng.randint(0, 10**6)}' for _ in range(n)) + '\n')
    return tests


def solve(inp):
    mod = 1000000007
    data = inp.split()
    out = []
    idx = 1
    for _ in range(int(data[0])):
        a = int(data[idx]); b = int(data[idx + 1]); c = int(data[idx + 2]); idx += 3
        if a % mod == 0:
            # Only an exponent of 0 (b == 0 and c > 0) gives 1; otherwise 0.
            out.append('1' if (b == 0 and c > 0) else '0')
        else:
            out.append(str(pow(a, pow(b, c, mod - 1), mod)))
    return '\n'.join(out) + '\n'
