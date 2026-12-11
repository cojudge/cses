DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
A fence consists of `n` vertical boards of width 1 with heights `x[1], ..., x[n]`. An advertisement is an axis-parallel rectangle placed on the fence: it covers a contiguous range of boards and its height cannot exceed the lowest of them.

For every window of `k` consecutive boards, from left to right, find the maximum area of an advertisement that fits entirely within that window.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the maximum area for each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['For board i let [l, r] be the maximal range where it is the lowest board. In a window starting at s the best rectangle of height x[i] has width min(r, s+k−1) − max(l, s) + 1, a piecewise linear function of s.', 'Insert these (at most three) linear pieces per board into a Li Chao tree over window starts and query every start. Areas reach 2·10^14.']

SAMPLES = [('8 3\n4 1 5 3 3 2 4 1\n', '5 6 9 6 6 4\n')]


def arr(k, vals):
    return f"{len(vals)} {k}\n" + " ".join(map(str, vals)) + "\n"


def gen(rng):
    R = lambda n, lo, hi: [rng.randint(lo, hi) for _ in range(n)]
    tests = [arr(1, [7]), arr(1, R(6, 1, 1000000000)), arr(5, R(5, 1, 1 + 3)), arr(4, [1] * 9)]
    tests += [arr(3, R(10, 1, 1 + 5)), arr(4, R(12, 1, 1000000000)), arr(37, R(1000, 1, 1 + 30)),
              arr(250, R(1500, 1, 1000)), arr(500, R(2000, 1, 1 + 2000))]
    tests += [arr(5000, [1000000000] * 20000), arr(4000, [rng.randint(1, 100) for _ in range(8000)])]
    # maximum: mountain-shaped heights with noise, so spans are long and clipped by windows
    n = 6000
    tests.append(arr(3000, [min(i, n - i) * 50 + rng.randint(1, 49) for i in range(n)]))
    return tests

