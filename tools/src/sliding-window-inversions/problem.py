DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, count its inversions: pairs of positions `i < j` inside the window with `x[i] > x[j]`.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the number of inversions in each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['Compress the values and keep the window in a Fenwick tree of counts.', 'Adding an element on the right creates one inversion per larger element in the window; removing the leftmost element removes one per smaller element. Counts reach about 2·10^10.']

SAMPLES = [('8 3\n1 2 3 2 5 2 4 4\n', '0 1 1 1 2 0\n')]


def arr(k, vals):
    return f"{len(vals)} {k}\n" + " ".join(map(str, vals)) + "\n"


def gen(rng):
    R = lambda n, lo, hi: [rng.randint(lo, hi) for _ in range(n)]
    tests = [arr(1, [7]), arr(1, R(6, 1, 1000000000)), arr(5, R(5, 1, 1 + 3)), arr(4, [1] * 9)]
    tests += [arr(3, R(10, 1, 1 + 5)), arr(4, R(12, 1, 1000000000)), arr(37, R(1000, 1, 1 + 30)),
              arr(250, R(1500, 1, 1000)), arr(500, R(2000, 1, 1 + 2000))]
    tests += [arr(70000, list(range(71000, 0, -1)))]
    tests.append(arr(5000, R(10000, 1, 100)))
    return tests

