DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given two arrays `a` and `b`, which are permutations, find a longest common subsequence of them: a sequence that appears as a subsequence (not necessarily contiguous) in both arrays. Print its length and one example attaining it. If there are several longest common subsequences, print any of them.

**Input**

- The first line contains `n` and `m`: the sizes of the arrays.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `m` integers `b[1], ..., b[m]`.

**Output**

- First print the length of a longest common subsequence.
- Then print one such subsequence. If the length is `0`, the second line is empty.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ a[i] ≤ n
- 1 ≤ b[i] ≤ m
- `a` is a permutation and `b` is a permutation
'''

HINTS = ['Record the position of every value in b. Reading the common values in the order they appear in a gives a sequence of positions in b, and a common subsequence is exactly an increasing subsequence of that sequence.']

SAMPLES = [('8 6\n3 1 2 8 5 7 6 4\n6 5 1 2 3 4\n', '3\n1 2 4\n')]


def gen(rng):
    def make(a, b):
        return f"{len(a)} {len(b)}\n" + ' '.join(map(str, a)) + "\n" + ' '.join(map(str, b)) + "\n"

    def shuffled_perm(n):
        p = list(range(1, n + 1))
        rng.shuffle(p)
        return p

    tests = [
        make([3, 1, 2, 8, 5, 7, 6, 4], [6, 5, 1, 2, 3, 4]),
        make([1], [1]),
        make([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        make([1, 2], [3, 1, 2]),
        make(shuffled_perm(1000), shuffled_perm(1000)),
    ]
    # One large test.
    tests.append(make(shuffled_perm(25000), shuffled_perm(25000)))
    return tests
