DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Consider this transformation of a string: first append the character `#` to it (`#` is smaller than every letter `a`–`z`). Then form all rotations of the resulting string, sort them in increasing lexicographic order, and read off the last character of each rotation in that order, producing a new string of the same length. For example, `babc` first becomes `babc#`; its sorted rotations are `#babc`, `abc#b`, `babc#`, `bc#ba` and `c#bab`, whose last characters give `cb#ab`.

You are given the transformed string (over `a`–`z` plus exactly one `#`). Recover the original string.

**Input**

- The only input line contains the transformed string, of length `n+1`, consisting of lowercase letters `a`–`z` and one `#`.

**Output**

Print the original string, of length `n`.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['This transformation is the Burrows-Wheeler transform; invert it with the LF-mapping built from character counts (the `#` row is the starting point).', 'Stable counting sort by character gives, for each row, the row whose rotation starts with the same character occurrence.']

SAMPLES = [('cb#ab\n', 'babc\n')]


def gen(rng):
    def bwt_naive(original):
        # Direct definition via sorting all rotations (small strings only).
        x = original + '#'
        rotations = sorted(x[i:] + x[:i] for i in range(len(x)))
        return ''.join(rot[-1] for rot in rotations)

    def bwt_block_decreasing(original):
        # Forward transform for originals made of blocks of decreasing
        # letters (each letter in one contiguous block, blocks z..a):
        # suffixes are then ordered first by their starting character
        # and, within a block, by decreasing starting position (the
        # shorter suffix has the smaller next character after the block).
        x = original + '#'
        n = len(x)
        order = sorted(range(n), key=lambda i: (0 if x[i] == '#' else ord(x[i]) - 96, -i))
        return ''.join(x[i - 1] for i in order)

    def random_original(n, alphabet):
        return ''.join(rng.choices(alphabet, k=n))

    def block_original(m):
        parts = []
        remaining = m
        for ch in 'zyxwvutsrqponmlkjihgfedcb':
            size = rng.randint(0, remaining)
            if size:
                parts.append(ch * size)
            remaining -= size
            if remaining == 0:
                break
        if remaining:
            parts.append('a' * remaining)
        return ''.join(parts)

    tests = [
        bwt_naive('a') + '\n',
        bwt_naive('aaaaa') + '\n',
        bwt_naive('babc') + '\n',
        bwt_naive('banana') + '\n',
        bwt_naive(random_original(10, 'abc')) + '\n',
        bwt_naive(random_original(100, 'abcdefghijklmnopqrstuvwxyz')) + '\n',
        bwt_naive(random_original(1000, 'abc')) + '\n',
        bwt_naive(random_original(2000, 'abcdefghijklmnopqrstuvwxyz')) + '\n',
    ]
    # Medium structured tests computed with the block ordering above.
    tests.append(bwt_block_decreasing(block_original(50000)) + '\n')
    tests.append(bwt_block_decreasing('a' * 50000) + '\n')
    # One maximum-size test.
    tests.append(bwt_block_decreasing(block_original(200000)) + '\n')
    return tests


def solve(inp):
    t = inp.split()[0]
    n = len(t)
    # Codes: '#' -> 0, 'a'..'z' -> 1..26 (the sorted order of characters).
    codes = [0 if ch == '#' else ord(ch) - 96 for ch in t]
    counts = [0] * 27
    for c in codes:
        counts[c] += 1
    starts = [0] * 27
    total = 0
    for c in range(27):
        starts[c] = total
        total += counts[c]

    # trans[i] = position in the sorted first column of the occurrence
    # of t[i] that is the i-th row's last character; invert the map.
    occ = starts[:]
    trans = [0] * n
    for i, c in enumerate(codes):
        trans[i] = occ[c]
        occ[c] += 1
    inv_trans = [0] * n
    for i, p in enumerate(trans):
        inv_trans[p] = i

    # Follow the inverse LF-mapping from the row ending with '#';
    # the emitted characters are the original string followed by '#'.
    row = codes.index(0)
    out = []
    for _ in range(n - 1):
        row = inv_trans[row]
        c = codes[row]
        out.append('#' if c == 0 else chr(c + 96))
    return ''.join(out) + '\n'
