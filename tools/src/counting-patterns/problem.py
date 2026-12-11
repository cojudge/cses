DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a string and `k` patterns. For each pattern, count the positions where it occurs in the string (occurrences may overlap).

**Input**

- The first line contains the string, of length `n`.
- The second line contains `k`.
- Each of the next `k` lines contains a pattern.

The string and the patterns consist of lowercase letters `a`–`z`.

**Output**

For each pattern, print the number of positions where it occurs.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ k ≤ 5·10^5
- the total length of the patterns is at most 5·10^5
'''

HINTS = ['In a suffix array, the suffixes that start with a pattern form one contiguous block; find its ends with two binary searches.', 'Alternatively, a suffix automaton state stores the number of end positions of its substrings. Note that occurrences may overlap.']

SAMPLES = [('aybabtu\n3\nbab\nabc\na\n', '1\n0\n2\n')]


def fmt(s, pats):
    return f'{s}\n{len(pats)}\n' + '\n'.join(pats) + '\n'


def gen(rng):
    def rs(n, alpha):
        return ''.join(rng.choice(alpha) for _ in range(n))

    def pats(s, k, maxlen, alpha, inside=0.6):
        out = []
        for _ in range(k):
            L = rng.randint(1, maxlen)
            if rng.random() < inside and L <= len(s):
                i = rng.randrange(len(s) - L + 1)
                out.append(s[i:i + L])
            else:
                out.append(rs(L, alpha))
        return out
    tests = [fmt('a', ['a', 'b', 'aa']), fmt('aaaaa', ['a', 'aa', 'aaa', 'aaaaa', 'aaaaaa', 'b'])]
    s = rs(30, 'ab')
    tests.append(fmt(s, pats(s, 60, 6, 'ab')))
    s = rs(2000, 'abc')
    tests.append(fmt(s, pats(s, 3000, 12, 'abc')))
    s = 'ab' * 10000
    tests.append(fmt(s, pats(s, 8000, 10, 'ab') + ['ab' * 10000, 'ba' * 9999 + 'b']))
    s = rs(50000, 'ab')
    tests.append(fmt(s, pats(s, 100000, 1, 'ab')))       # many patterns, all of length 1
    s = rs(50000, 'abcdefghijklmnopqrstuvwxyz')
    tests.append(fmt(s, pats(s, 8000, 20, 'abcdefghijklmnopqrstuvwxyz', 0.5)))
    s = 'a' * 20000
    tests.append(fmt(s, ['a' * L for L in range(1, 990)]))  # long patterns that occur very often
    return tests
