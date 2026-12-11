DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A monotone subsequence of a sequence is a subsequence that is either increasing or decreasing. For example, `[2, 4, 5]` and `[4, 3]` are monotone subsequences of `[2, 1, 4, 5, 3]`.

For each test, construct a permutation of `1, 2, ..., n` in which the longest monotone subsequence has exactly `k` elements.

**Input**

- The first line contains `t`, the number of tests.
- Each of the next `t` lines contains two integers `n` and `k`.

**Output**

For each test, print one line: a valid permutation, or `IMPOSSIBLE` if none exists. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ t ≤ 1000
- 1 ≤ k ≤ n ≤ 100
'''

HINTS = [
    'By the Erdős–Szekeres theorem, every permutation of length n > k² has a monotone subsequence longer than k.',
    'If n ≤ k², split the numbers into blocks of k consecutive values, write each block increasing, and order the blocks from the largest values to the smallest.',
]

SAMPLES = [('3\n5 3\n5 2\n7 7\n', '2 1 4 5 3\nIMPOSSIBLE\n1 2 3 4 5 6 7\n')]


def pack(pairs):
    return f'{len(pairs)}\n' + ''.join(f'{n} {k}\n' for n, k in pairs)


def gen(rng):
    allpairs = [(n, k) for n in range(1, 101) for k in range(1, n + 1)]
    rng.shuffle(allpairs)
    tests = ['1\n1 1\n', '4\n2 1\n2 2\n3 1\n4 2\n', '3\n100 10\n100 9\n99 10\n']
    for i in range(0, len(allpairs), 1000):
        tests.append(pack(allpairs[i:i + 1000]))
    tests.append(pack([(100, rng.randint(10, 100)) for _ in range(1000)]))
    tests.append(pack([(k * k, k) for k in range(1, 11)] + [(k * k + 1, k) for k in range(1, 10)]))
    return tests
