DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given an array of `n` distinct integers, in one move you may swap adjacent elements. Transform the array into a *pyramid*: first non-decreasing, then non-increasing (one of the two parts may be empty, so a purely increasing or decreasing array also counts). What is the minimum number of adjacent swaps needed?

**Input**

- The first line contains `n`.
- The second line contains `n` distinct integers `x[1], ..., x[n]`.

**Output**

Print the minimum number of adjacent swaps.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- all `x[i]` are distinct
'''

HINTS = ['Sort elements by value. For the element of rank i, larger elements split into those already before it and those after it in the initial array; placing it on the left or right side of the pyramid costs one of those two counts, and the choices are independent.']

SAMPLES = [('4\n2 1 5 3\n', '1\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make([2, 1, 5, 3]),
        make([42]),
        make([1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1]),
        make([3, 1, 4, 2, 5]),
    ]
    perm = list(range(1, 1001))
    rng.shuffle(perm)
    tests.append(make(perm))
    # One large test: a random permutation of 1..n.
    perm = list(range(1, 30001))
    rng.shuffle(perm)
    tests.append(make(perm))
    return tests
