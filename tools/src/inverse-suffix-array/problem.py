DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
The suffix array of a string of length `n` is the permutation of `1, 2, ..., n` that lists the starting positions of the suffixes in lexicographic order. Given a suffix array, reconstruct a string of lowercase letters `a`–`z` that has exactly this suffix array.

**Input**

- The first line contains `n`.
- The second line contains `n` integers: the suffix array.

**Output**

Print a string of letters `a`–`z` whose suffix array is the given one. If there are several, print any of them. If no such string exists, print `-1`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- the input is a permutation of `1, ..., n`
'''

HINTS = ['Give the first suffix in the array the letter a and walk through the array, deciding for each neighbour pair whether the letter must increase.',
         'Two adjacent suffixes p, q (p before q) may start with the same letter iff the suffix after p comes before the suffix after q (the empty suffix is smallest). Increase the letter only when forced; more than 26 letters means -1.']

SAMPLES = [('7\n4 1 3 5 6 7 2\n', 'aybabtu\n')]


def rs(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def suffix_array(s):
    """Prefix doubling (Python, fine for test generation)."""
    n = len(s)
    rank = [ord(c) for c in s]
    sa = list(range(n))
    k = 1
    while True:
        key = [(rank[i], rank[i + k] if i + k < n else -1) for i in range(n)]
        sa.sort(key=lambda i: key[i])
        new = [0] * n
        for j in range(1, n):
            new[sa[j]] = new[sa[j - 1]] + (key[sa[j]] != key[sa[j - 1]])
        rank = new
        if rank[sa[-1]] == n - 1:
            return sa
        k *= 2


def fmt(sa):
    return f'{len(sa)}\n' + ' '.join(str(i + 1) for i in sa) + '\n'


def gen(rng):
    tests = ['1\n1\n', '2\n1 2\n', '2\n2 1\n', '3\n3 2 1\n']
    for n, alpha in ((10, 'ab'), (300, 'abc'), (2000, 'abcdefghijklmnopqrstuvwxyz')):
        tests.append(fmt(suffix_array(rs(rng, n, alpha))))
    tests.append(fmt(suffix_array('zyxwvutsrqponmlkjihgfedcba' * 4)))   # needs all 26 letters
    p = list(range(100))
    rng.shuffle(p)
    tests.append(fmt(p))                                                   # random permutation: almost surely -1
    tests.append(fmt(suffix_array(rs(rng, 20000, 'abcdefghijklmnopqrstuvwxyz'))))
    p = list(range(20000))
    rng.shuffle(p)
    tests.append(fmt(p))
    tests.append(fmt(suffix_array('ab' * 10000)))
    return tests
