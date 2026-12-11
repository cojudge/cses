DIFFICULTY = 'Easy'
COMPARE = 'float:1e-6'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A fair dice is thrown `n` times; each throw is equally likely to show `1, 2, 3, 4, 5` or `6`. What is the probability that the sum of the outcomes lies between `a` and `b` (inclusive)?

**Input**

- The only input line contains three integers `n`, `a` and `b`.

**Output**

Print the probability rounded to six decimal places.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ a ≤ b ≤ 6n
'''

HINTS = ['Count outcomes by their sum with a DP over throws: dp[s] accumulates counts shifting by 1..6 each throw. Divide by 6^n at the end.']

SAMPLES = [('2 9 10\n', '0.194444\n')]


def gen(rng):
    tests = [
        '1 1 6\n',
        '1 1 1\n',
        '1 6 6\n',
        '2 9 10\n',
        '100 300 300\n',
        '100 1 600\n',
        '100 6 594\n',
    ]
    for _ in range(4):
        n = rng.randint(1, 100)
        a = rng.randint(1, 6 * n)
        b = rng.randint(a, 6 * n)
        tests.append(f'{n} {a} {b}\n')
    # One maximum-size test.
    tests.append('100 200 400\n')
    return tests


def solve(inp):
    n, a, b = map(int, inp.split()[:3])
    dp = [0] * (6 * n + 1)
    dp[0] = 1
    for _ in range(n):
        ndp = [0] * (6 * n + 1)
        for s, c in enumerate(dp):
            if c:
                for d in range(1, 7):
                    ndp[s + d] += c
        dp = ndp
    prob = sum(dp[a:b + 1]) / 6 ** n
    return f'{prob:.6f}\n'
