DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given a string and `k` patterns. For each pattern, decide whether it occurs in the string as a contiguous substring.

**Input**

- The first line contains the string, of length `n`.
- The second line contains `k`.
- Each of the next `k` lines contains a pattern.

The string and the patterns consist of lowercase letters `a`–`z`.

**Output**

For each pattern, print `YES` if it occurs in the string and `NO` otherwise.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ k ≤ 5·10^5
- the total length of the patterns is at most 5·10^5
'''

HINTS = ['Build a suffix automaton (or suffix array) of the string once.', 'A pattern occurs iff it can be read along transitions of the suffix automaton from the start state (or iff a binary search over the suffix array finds a suffix starting with it).']

SAMPLES = [('aybabtu\n3\nbab\nabc\nayba\n', 'YES\nNO\nYES\n')]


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
    s = rs(100000, 'abcdefghijklmnopqrstuvwxyz')
    tests.append(fmt(s, pats(s, 25000, 40, 'abcdefghijklmnopqrstuvwxyz', 0.5)))
    s = 'a' * 20000
    tests.append(fmt(s, ['a' * L for L in range(1, 990)]))  # long patterns that occur very often
    return tests
