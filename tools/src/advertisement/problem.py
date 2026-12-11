DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A fence consists of `n` vertical boards of width `1` with heights `k[1], ..., k[n]`. Attach a rectangular advertisement to the fence (its bottom on the ground, possibly spanning several boards) so that the rectangle lies within the fence silhouette. What is the maximum possible area?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `k[1], ..., k[n]`.

**Output**

Print the maximum area.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ k[i] ≤ 10^9
'''

HINTS = ['Use a monotone increasing stack over the heights (with a zero-height sentinel at the end): each board popped determines the widest rectangle of its height.']

SAMPLES = [('8\n4 1 5 3 3 2 4 1\n', '10\n')]


def gen(rng):
    def make(heights):
        return f"{len(heights)}\n" + ' '.join(map(str, heights)) + "\n"

    tests = [
        make([7]),
        make([5, 5, 5, 5]),
        make([1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1]),
        make([4, 1, 5, 3, 3, 2, 4, 1]),
        make([10, 1, 10, 1, 10]),
    ]
    tests.append(make([rng.randint(1, 10 ** 9) for _ in range(3000)]))
    # One large test.
    tests.append(make([1000] * 120000))
    return tests


def solve(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    h = data[1:1 + n]
    best = 0
    stack = []  # indices with increasing heights
    for i in range(n + 1):
        cur = h[i] if i < n else 0
        while stack and h[stack[-1]] > cur:
            height = h[stack.pop()]
            left = stack[-1] if stack else -1
            area = height * (i - left - 1)
            if area > best:
                best = area
        stack.append(i)
    return f'{best}\n'
