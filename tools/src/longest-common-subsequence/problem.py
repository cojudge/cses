DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given two arrays of integers. Find a longest sequence that appears in both arrays as a subsequence, that is, whose elements occur in both arrays in the same order (not necessarily next to each other).

**Input**

- The first line contains `n` and `m`: the lengths of the two arrays.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `m` integers `b[1], ..., b[m]`.

**Output**

First print the length `k` of a longest common subsequence. Then print one such subsequence on the next line (`k` integers). If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 1000
- 1 ≤ a[i], b[i] ≤ 10^9
'''

HINTS = ['Let L[i][j] be the LCS length of the first i elements of a and the first j of b. To recover a subsequence, walk back from L[n][m].']

SAMPLES = [('8 6\n3 1 3 2 7 4 8 2\n6 5 1 2 3 4\n', '3\n1 2 4\n')]


def gen(rng):
    def case(n, m, k):
        a = [rng.randint(1, k) for _ in range(n)]
        b = [rng.randint(1, k) for _ in range(m)]
        return f'{n} {m}\n' + ' '.join(map(str, a)) + '\n' + ' '.join(map(str, b)) + '\n'
    tests = ['1 1\n5\n5\n', '1 1\n5\n6\n', '3 3\n1 2 3\n3 2 1\n', '4 2\n1 2 1 2\n2 1\n']
    tests += [case(10, 12, 3), case(30, 40, 5), case(100, 100, 10), case(200, 150, 10**9)]
    tests.append(case(1000, 1000, 2))
    tests.append('1000 1000\n' + ' '.join(['7'] * 1000) + '\n' + ' '.join(['7'] * 1000) + '\n')
    tests.append(case(1000, 1000, 50))
    return tests
