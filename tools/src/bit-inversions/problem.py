DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given a bit string of length `n`. There are `m` operations, each flipping one bit (positions are 1-based). After every operation, print the length of the longest substring consisting of equal bits.

**Input**

- The first line contains a bit string of length `n` over `0` and `1`.
- The second line contains `m`.
- The third line contains `m` integers giving the positions to flip, in order.

**Output**

After each flip, print the longest equal-bit substring length. Separate the answers with spaces.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ x[i] ≤ n
'''

HINTS = ['A segment tree node stores, for 0-runs and 1-runs separately, the longest prefix, suffix and internal run lengths of its segment, plus a lazy flip flag swapping the two colours.']

SAMPLES = [('001011\n3\n3 2 5\n', '4 2 3\n')]


def gen(rng):
    def make(bits, updates):
        return bits + f"\n{len(updates)}\n" + ' '.join(map(str, updates)) + "\n"

    tests = [
        make('001011', [3, 2, 5]),
        make('0', [1, 1, 1, 1, 1]),
        make('00000', [3, 3, 1, 5]),
        make('0101010101', [2, 4, 6, 8, 10]),
    ]
    for n, m in ((20, 20), (1000, 1000)):
        bits = ''.join(rng.choices('01', k=n))
        updates = [rng.randint(1, n) for _ in range(m)]
        tests.append(make(bits, updates))
    # One large test.
    n = 60000
    bits = ''.join(rng.choices('01', k=n))
    updates = [rng.randint(1, n) for _ in range(60000)]
    tests.append(make(bits, updates))
    return tests
