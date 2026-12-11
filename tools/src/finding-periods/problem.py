DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A *period* of a string is a prefix that generates the whole string by repeating it; the last repetition may be partial, so a period of length `p` means every character equals the character `p` positions earlier. For example, `abc` is a period of `abcabca`, as are `abcabc` and the whole string. Find the lengths of all periods of the given string.

**Input**

- The only input line contains a string of length `n` consisting of lowercase letters `a`–`z`.

**Output**

Print all period lengths in increasing order, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['Length p is a period exactly when n-p is a border length (a prefix that is also a suffix), with border 0 giving p = n.', 'Compute the prefix function pi and follow pi links from pi[n-1] to collect all borders.']

SAMPLES = [('abcabca\n', '3 6 7\n')]


def gen(rng):
    def random_text(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    tests = [
        'a\n',
        'aaaa\n',
        'abab\n',
        'abcabca\n',
        'abcd\n',
        random_text(1000, 'ab'),
        random_text(10000, 'abc'),
        'abc' * 6667,
        'ab' * 100000,
    ]
    # One large test. A random string has (almost surely) only
    # the trivial period n, which keeps the output small; the length
    # still forces a linear-time prefix-function computation.
    tests.append(random_text(120000, 'abcdefghijklmnopqrstuvwxyz'))
    return tests


def solve(inp):
    s = inp.split()[0]
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j

    # Border lengths of the whole string, longest first, then 0.
    borders = []
    length = pi[-1] if n else 0
    while length > 0:
        borders.append(length)
        length = pi[length - 1]
    borders.append(0)

    # Period lengths are n - border, in increasing order.
    periods = sorted(n - b for b in borders)
    return ' '.join(map(str, periods)) + '\n'
