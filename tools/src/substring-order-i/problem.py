DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a string of length `n`. List all of its distinct substrings in lexicographic order. What is the `k`-th substring in this list?

**Input**

- The first line contains a string of length `n` consisting of letters `a`–`z`.
- The second line contains `k`.

**Output**

Print the `k`-th smallest distinct substring.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ k ≤ n(n+1)/2
- `k` does not exceed the number of distinct substrings
'''

HINTS = ['In suffix array order, suffix sa[i] contributes the new distinct substrings of lengths lcp[i]+1, ..., n − sa[i], and they come in lexicographic order.',
         'Skip whole suffixes while k is larger than their number of new substrings; then the answer is a prefix of the current suffix. k needs 64 bits.']

SAMPLES = [('babaacbaab\n10\n', 'aba\n')]


def rs(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def distinct_count(s):
    """Number of distinct substrings, via a suffix automaton (used to keep k valid)."""
    nxt, link, length = [{}], [-1], [0]
    last = 0
    for ch in s:
        cur = len(nxt)
        nxt.append({}); link.append(0); length.append(length[last] + 1)
        p = last
        while p != -1 and ch not in nxt[p]:
            nxt[p][ch] = cur
            p = link[p]
        if p != -1:
            q = nxt[p][ch]
            if length[p] + 1 == length[q]:
                link[cur] = q
            else:
                clone = len(nxt)
                nxt.append(dict(nxt[q])); link.append(link[q]); length.append(length[p] + 1)
                while p != -1 and nxt[p].get(ch) == q:
                    nxt[p][ch] = clone
                    p = link[p]
                link[q] = link[cur] = clone
        last = cur
    return sum(length[v] - length[link[v]] for v in range(1, len(nxt)))


def gen(rng):
    tests = []
    for s, ks in (('a', [1]), ('aaaa', [1, 4]), ('abc', [1, 6]), (rs(rng, 30, 'ab'), None), (rs(rng, 2000, 'abc'), None),
                  ('a' * 30000, [30000]), (rs(rng, 30000, 'abcdefghijklmnopqrstuvwxyz'), None), (rs(rng, 30000, 'ab'), None)):
        total = distinct_count(s)
        for k in (ks or [rng.randint(1, total), total]):
            tests.append(f'{s}\n{k}\n')
    return tests
