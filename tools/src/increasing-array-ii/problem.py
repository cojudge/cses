DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array `x[1], ..., x[n]`, change its elements by increasing or decreasing any element by `1` per move, so that the resulting array is non-decreasing (`b[i] ≤ b[i+1]` for all `i`). What is the minimum total number of moves? The modified values may be any integers.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the minimum number of moves.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Maintain the convex piecewise-linear DP for the best cost of a prefix ending with a given value, using the slope trick: each element adds |b - x[i]| after taking the prefix minimum over the previous position.']

SAMPLES = [('5\n3 8 5 6 5\n', '4\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make([3, 8, 5, 6, 5]),
        make([5]),
        make([1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1]),
        make([7, 7, 7, 7]),
        make([1000000000, 1, 1000000000, 1]),
    ]
    tests.append(make([rng.randint(1, 1000) for _ in range(1000)]))
    # One maximum-size test.
    tests.append(make([rng.randint(1, 10 ** 9) for _ in range(200000)]))
    return tests


def solve(inp):
    import heapq

    data = list(map(int, inp.split()))
    n = data[0]
    xs = data[1:1 + n]

    # Slope trick for f(b) = min cost of a non-decreasing prefix
    # ending with value b. L (max-heap) and R (min-heap) hold the
    # breakpoints; the minimum value is f. Adding |b - x| and then
    # taking the prefix minimum (clearing R) enforces the next
    # element being at least the previous one.
    low = []   # max-heap via negatives
    high = []  # min-heap
    best = 0
    for x in xs:
        high.clear()
        heapq.heappush(low, -x)
        heapq.heappush(high, x)
        mx = -heapq.heappop(low)
        mn = heapq.heappop(high)
        if mx > mn:
            best += mx - mn
            heapq.heappush(low, -mn)
            heapq.heappush(high, mx)
        else:
            heapq.heappush(low, -mx)
            heapq.heappush(high, mn)
    return f'{best}\n'
