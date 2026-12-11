DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Count the ways to place `k` bishops on an `n x n` chessboard so that no two bishops attack each other. Two bishops attack each other exactly when they lie on a common diagonal (in either direction).

**Input**

- The only input line contains `n` and `k`.

**Output**

Print the number of placements modulo `1\\,000\\,000\\,007`.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ k ≤ n^2
'''

HINTS = ['Bishops on black squares never attack bishops on white squares, and within one colour the anti-diagonal rows are nested intervals after rotating the board by 45 degrees. Process those rows in increasing width.']

SAMPLES = [('5 4\n', '2728\n')]


def gen(rng):
    tests = ['1 1\n', '2 1\n', '2 2\n', '2 3\n', '3 1\n', '3 4\n', '5 4\n', '8 8\n']
    for _ in range(2):
        n = rng.randint(10, 200)
        tests.append(f'{n} {rng.randint(1, n * n)}\n')
    # One maximum-size test.
    tests.append('500 500\n')
    return tests


def solve(inp):
    MOD = 1000000007
    n, k = map(int, inp.split()[:2])

    def diag_len(s):
        return min(s, 2 * n - 2 - s) + 1

    def colour_poly(widths):
        # Rook placements on rows whose column sets are nested
        # intervals, processed in increasing width: a row of width a
        # can take a bishop in a - (t-1) of its cells when t-1 bishops
        # are already placed in smaller rows.
        widths = sorted(widths)
        dp = [0] * (min(k, len(widths)) + 1)
        dp[0] = 1
        placed_limit = 0
        for a in widths:
            upper = min(placed_limit + 1, k)
            for t in range(upper, 0, -1):
                ways = a - (t - 1)
                if ways > 0:
                    dp[t] = (dp[t] + dp[t - 1] * ways) % MOD
            placed_limit = upper
        return dp

    black = colour_poly([diag_len(s) for s in range(0, 2 * n - 1, 2)])
    white = colour_poly([diag_len(s) for s in range(1, 2 * n - 1, 2)])

    answer = 0
    for i, ways_black in enumerate(black):
        j = k - i
        if 0 <= j < len(white):
            answer = (answer + ways_black * white[j]) % MOD
    return f'{answer}\n'
