DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
The edit distance between two strings is the minimum number of operations that turn the first string into the second. In one operation you can

- insert one character at any position,
- delete one character, or
- replace one character with another.

For example, the edit distance between `LOVE` and `MOVIE` is 2 (replace `L` by `M`, then insert `I`).

Given two strings, compute their edit distance.

**Input**

- The first line contains a string of `n` characters.
- The second line contains a string of `m` characters.

Both strings consist only of uppercase letters `A`-`Z`.

**Output**

The edit distance.

**Constraints:**

- 1 ≤ n, m ≤ 5000
'''

HINTS = ['Let d[i][j] be the distance between the first i characters of one string and the first j of the other; look at the last character of each prefix.']

SAMPLES = [('LOVE\nMOVIE\n', '2\n')]


def gen(rng):
    def rs(n, k):
        return ''.join(chr(65 + rng.randrange(k)) for _ in range(n))

    def mutate(s, k, edits):
        s = list(s)
        for _ in range(edits):
            op = rng.randrange(3)
            if op == 0 and s:
                s[rng.randrange(len(s))] = chr(65 + rng.randrange(k))
            elif op == 1 and len(s) > 1:
                del s[rng.randrange(len(s))]
            else:
                s.insert(rng.randrange(len(s) + 1), chr(65 + rng.randrange(k)))
        return ''.join(s)

    tests = ['A\nA\n', 'A\nB\n', 'AB\nBA\n', 'ABC\nA\n', 'A\nXYZXYZ\n', 'SUNDAY\nSATURDAY\n']
    for n, k in ((10, 3), (60, 4), (500, 26)):
        a = rs(n, k)
        tests.append(a + '\n' + mutate(a, k, n // 5) + '\n')
    tests.append(rs(300, 2) + '\n' + rs(250, 2) + '\n')
    tests.append('A' * 5000 + '\n' + 'B' * 5000 + '\n')
    a = rs(5000, 26)
    tests.append(a + '\n' + mutate(a, 26, 1500) + '\n')
    return tests
