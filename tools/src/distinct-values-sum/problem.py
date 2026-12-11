DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array `x[1], ..., x[n]`, let `d(a, b)` be the number of distinct values in the subarray `x[a], ..., x[b]`. Compute the sum of `d(a, b)` over all subarrays.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the sum of distinct-value counts over all subarrays.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Swap the summation: for each distinct value, count the subarrays that contain it at least once. Those are all subarrays minus the subarrays inside the gaps between consecutive occurrences.']

SAMPLES = [('5\n1 2 3 1 1\n', '29\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make([42]),
        make([1, 2, 3, 1, 1]),
        make([7, 7, 7, 7]),
        make([1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1]),
    ]
    tests.append(make([rng.randint(1, 10 ** 9) for _ in range(1000)]))
    # One large test.
    tests.append(make([rng.randint(1, 100) for _ in range(100000)]))
    return tests


def solve(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    xs = data[1:1 + n]

    # Answer = sum over distinct values v of (#subarrays containing v)
    #        = (#distinct) * (#subarrays) - sum over v of (#subarrays
    #          avoiding v), where the latter splits into gaps between
    #          consecutive occurrences of v.
    last_pos = {}
    avoiding = 0
    for i, x in enumerate(xs):
        if x in last_pos:
            gap = i - last_pos[x] - 1
        else:
            gap = i  # elements before the first occurrence
        avoiding += gap * (gap + 1) // 2
        last_pos[x] = i
    for pos in last_pos.values():
        gap = n - 1 - pos
        avoiding += gap * (gap + 1) // 2
    total_subarrays = n * (n + 1) // 2
    return f"{len(last_pos) * total_subarrays - avoiding}\n"
