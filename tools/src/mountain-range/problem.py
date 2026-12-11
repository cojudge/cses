DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` mountains in a row with heights `h[1], ..., h[n]`. You start a hang-gliding route on some mountain. From mountain `a` you can glide to mountain `b` when `a` is taller than `b` and every mountain strictly between `a` and `b` is shorter than `b` (there is no condition to check when `a` and `b` are adjacent). You may glide repeatedly, each time to a shorter mountain. What is the maximum number of mountains you can visit on one route?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `h[1], ..., h[n]`.

**Output**

Print the maximum number of mountains in a route.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ h[i] ≤ 10^9
'''

HINTS = ['Think about which taller mountains can glide directly to a given mountain: only the nearest taller-or-equal mountains on each side can, because any farther one has a mountain at least as tall as the destination in between.']

SAMPLES = [('10\n20 15 17 35 25 40 12 19 13 12\n', '5\n')]


def gen(rng):
    tests = [
        '1\n42\n',
        '2\n1 2\n',
        '5\n5 4 3 2 1\n',
        '5\n1 2 3 4 5\n',
        '6\n7 7 7 7 7 7\n',
        '4\n3 1 2 1\n',
        '10\n20 15 17 35 25 40 12 19 13 12\n',
        '8\n4 4 1 4 2 2 3 1\n',
    ]
    # A medium decreasing sequence (every mountain can be visited)
    # and a medium random array with many duplicate heights.
    m = 20000
    tests.append(f'{m}\n' + ' '.join(str(m - i) for i in range(m)) + '\n')
    vals = [rng.randint(1, 100) for _ in range(m)]
    tests.append(f'{m}\n' + ' '.join(map(str, vals)) + '\n')
    # One maximum-size test.
    vals = [rng.randint(1, 1000) for _ in range(30000)]
    tests.append(f'30000\n' + ' '.join(map(str, vals)) + '\n')
    return tests


def solve(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    h = data[1:1 + n]

    # prev_ge[i]: nearest index to the left with height >= h[i] (-1 if none)
    prev_ge = []
    stack = []
    for i in range(n):
        while stack and h[stack[-1]] < h[i]:
            stack.pop()
        prev_ge.append(stack[-1] if stack else -1)
        stack.append(i)

    # next_ge[i]: nearest index to the right with height >= h[i]
    next_ge = [-1] * n
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and h[stack[-1]] < h[i]:
            stack.pop()
        next_ge[i] = stack[-1] if stack else -1
        stack.append(i)

    # Only prev_ge / next_ge can glide directly to i (see editorial):
    # a taller mountain farther away has a mountain >= h[i] in between.
    # Process tallest first so those predecessors are already done.
    dp = [1] * n
    for i in sorted(range(n), key=lambda i: -h[i]):
        best = 1
        for a in (prev_ge[i], next_ge[i]):
            if a != -1 and h[a] > h[i]:
                if dp[a] + 1 > best:
                    best = dp[a] + 1
        dp[i] = best
    return f"{max(dp) if dp else 0}\n"
