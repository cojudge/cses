DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a string of length `n`. List all of its `n(n+1)/2` substrings in lexicographic order, keeping repetitions (a substring that occurs at several positions appears that many times). What is the `k`-th substring in this list?

**Input**

- The first line contains a string of length `n` consisting of letters `a`–`z`.
- The second line contains `k`.

**Output**

Print the `k`-th smallest substring.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ k ≤ n(n+1)/2
'''

HINTS = ['Build the answer letter by letter. For a prefix P, the substrings equal to P come first (one per occurrence), followed by those that extend P with a, then with b, and so on.',
         'The suffixes starting with P form a block of the suffix array; with prefix sums of the suffix lengths you can count the substrings that start with P + c in O(1) after locating its sub-block.']

SAMPLES = [('baabaa\n10\n', 'ab\n')]


def rs(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def gen(rng):
    tests = []
    for s in ('a', 'aaaa', 'abc', rs(rng, 30, 'ab'), rs(rng, 2000, 'abc'), 'a' * 15000,
              rs(rng, 15000, 'abcdefghijklmnopqrstuvwxyz'), rs(rng, 15000, 'ab')):
        total = len(s) * (len(s) + 1) // 2
        ks = [1, total] if len(s) < 5 else [rng.randint(1, total), total]
        for k in ks:
            tests.append(f'{s}\n{k}\n')
    return tests
