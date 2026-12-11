DIFFICULTY = 'Easy'
COMPARE = 'tokens'

STATEMENT = '''
For a string of `n` characters indexed `1, 2, ..., n`, compute two functions:

- `z(i)`: the length of the longest substring starting at position `i` that is also a prefix of the string; by definition `z(1) = 0`.
- `π(i)`: the length of the longest substring ending at position `i` that is also a prefix of the string and has length at most `i − 1`.

These are the functions used by the Z-algorithm and by the Knuth–Morris–Pratt algorithm.

**Input**

The only line contains a string of length `n` consisting of letters `a`–`z`.

**Output**

Print two lines: the values `z(1), ..., z(n)`, then the values `π(1), ..., π(n)`.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['Z-algorithm: keep the rightmost segment [l, r) known to match a prefix; inside it, z(i) starts from min(r − i, z(i − l)) and is extended by direct comparison.',
         'Prefix function: π(i) is obtained from π(i−1) by falling back along π values until the next character matches.']

SAMPLES = [('abaabca\n', '0 0 1 2 0 0 1\n0 0 1 1 2 0 1\n')]


def rs(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def gen(rng):
    return ['a\n', 'aaaaa\n', 'abacabadabacaba\n', rs(rng, 30, 'ab') + '\n', rs(rng, 3000, 'ab') + '\n',
            ('aab' * 20000)[:20000] + '\n', rs(rng, 20000, 'abcdefghijklmnopqrstuvwxyz') + '\n',
            'a' * 20000 + '\n', blocks(rng)]


def blocks(rng):
    """The one large test (n = 10^5): runs of 500..1000 a's separated by b's. Values stay small (compact
    output), but the sum of z values is about 3.5·10^7, so naive Z / prefix-function loops are far too slow."""
    parts, n = [], 0
    while n < 100000:
        L = rng.randint(500, 1000)
        parts.append('a' * L + 'b')
        n += L + 1
    return ''.join(parts)[:100000] + '\n'
