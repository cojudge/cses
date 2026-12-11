DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a window size `k`. You may change any element by any amount; changing an element by `d` (up or down) costs `d`. For every window of `k` consecutive elements, from left to right, find the minimum total cost to make all elements of that window equal. Each window is considered on its own (the changes are not actually applied).

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the minimum cost for each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['It is optimal to make every element equal to a median of the window.', 'Maintain the two halves of the window together with their sums; the cost is (median·|lower| − sum(lower)) + (sum(upper) − median·|upper|). Costs exceed 32 bits.']

SAMPLES = [('8 3\n2 4 3 5 8 1 2 1\n', '2 2 5 7 7 1\n')]


def arr(k, vals):
    return f"{len(vals)} {k}\n" + " ".join(map(str, vals)) + "\n"


def gen(rng):
    R = lambda n, lo, hi: [rng.randint(lo, hi) for _ in range(n)]
    tests = [arr(1, [7]), arr(1, R(6, 1, 1000000000)), arr(5, R(5, 1, 1 + 3)), arr(4, [1] * 9)]
    tests += [arr(3, R(10, 1, 1 + 5)), arr(4, R(12, 1, 1000000000)), arr(37, R(1000, 1, 1 + 30)),
              arr(250, R(1500, 1, 1000)), arr(500, R(2000, 1, 1 + 2000))]
    tests += [arr(4000, [1, 1000000000] * 4000)]
    tests.append(arr(5000, R(10000, 1, 100)))
    return tests

