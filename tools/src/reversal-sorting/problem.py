DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a permutation of `1, ..., n`, sort it in increasing order by reversing subarrays. You may use at most `n` reversals: each reversal chooses positions `a ≤ b` and reverses the subarray from `a` to `b`. Print a sequence of reversals that sorts the array. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains a permutation of `1, ..., n`.

**Output**

First print `k`, the number of reversals (`k ≤ n`). Then print `k` lines, each with two integers `a b` describing a reversal of positions `a..b` (1-based).

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- the input is a permutation of `1, ..., n`
'''

HINTS = ['Place values 1, 2, ... in order: reverse the subarray from the current position to wherever the needed value sits. Maintain the sequence in an implicit treap with lazy reversal to find positions fast.']

SAMPLES = [('4\n2 3 1 4\n', '2\n1 3\n2 3\n')]


def gen(rng):
    def make(perm):
        return f"{len(perm)}\n" + ' '.join(map(str, perm)) + "\n"

    tests = [
        make([2, 3, 1, 4]),
        make([1]),
        make([1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1]),
        make([2, 1]),
    ]
    perm = list(range(1, 1001))
    rng.shuffle(perm)
    tests.append(make(perm))
    # One large test.
    perm = list(range(1, 100001))
    rng.shuffle(perm)
    tests.append(make(perm))
    return tests
