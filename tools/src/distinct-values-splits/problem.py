DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` integers, count the ways to split it into contiguous segments so that every segment consists of distinct values. Print the answer modulo `1,000,000,007`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

- Print the number of valid splits modulo `1,000,000,007`.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Let dp[i] be the number of valid splits of the first i elements. The last segment must start after the previous occurrence of any repeated value, which a sliding window maintains.']

SAMPLES = [('4\n1 2 1 3\n', '6\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make([1]),
        make([1, 2, 1, 3]),
        make([7, 7, 7, 7]),
        make(list(range(1, 101))),
        make([rng.randint(1, 5) for _ in range(1000)]),
        make([rng.randint(1, 10 ** 9) for _ in range(2000)]),
    ]
    # One large test.
    tests.append(make(rng.sample(range(1, 60001), 60000)))
    return tests


def solve(inp):
    MOD = 1_000_000_007
    data = list(map(int, inp.split()))
    if not data:
        return ''
    n = data[0]
    xs = data[1:1 + n]

    # dp[i] = number of valid splits of the first i elements.
    # pref[i] = dp[0] + ... + dp[i]. If L is the smallest index such
    # that x[L..i] has distinct values, the last segment can start at
    # any of L..i, giving dp[i] = sum of dp[L-1..i-1].
    dp = [0] * (n + 1)
    pref = [0] * (n + 1)
    dp[0] = 1
    pref[0] = 1
    last_pos = {}
    left = 1
    for i in range(1, n + 1):
        x = xs[i - 1]
        if x in last_pos:
            left = max(left, last_pos[x] + 1)
        last_pos[x] = i
        value = pref[i - 1] - (pref[left - 2] if left >= 2 else 0)
        dp[i] = value % MOD
        pref[i] = (pref[i - 1] + dp[i]) % MOD
    return f"{dp[n]}\n"
