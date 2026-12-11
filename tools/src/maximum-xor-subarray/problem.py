DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array of `n` integers. The xor sum of a subarray is the xor of all its elements. Find the largest xor sum over all non-empty contiguous subarrays.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

The maximum xor sum of a subarray.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ x[i] ≤ 10^9
'''

HINTS = [
    'The xor of x[l..r] equals p[r] xor p[l-1], where p is the prefix xor array with p[0] = 0.',
    'Store prefix xors in a binary trie and, for each new prefix, walk the trie choosing the opposite bit whenever possible.',
]

SAMPLES = [('4\n5 1 5 9\n', '13\n')]


def arr(rng, n, lo=0, hi=10**9, head=None):
    h = head if head is not None else f'{n}'
    return f'{h}\n' + ' '.join(str(rng.randint(lo, hi)) for _ in range(n)) + '\n'


def gen(rng):
    return ['1\n0\n', '1\n1000000000\n', '3\n6 6 6\n', '2\n536870912 536870911\n',
            arr(rng, 8, 0, 15), arr(rng, 100, 0, 10**9), arr(rng, 2000, 0, 1 << 12),
            arr(rng, 200000, 0, 1000)]


def solve(inp):
    d = list(map(int, inp.split()))
    n = d[0]
    pref = [0]
    for x in d[1:n + 1]:
        pref.append(pref[-1] ^ x)
    # bit-by-bit greedy with hash sets (independent of the trie approach)
    ans = 0
    for b in range(29, -1, -1):
        cand = ans | (1 << b)
        heads = {p >> b for p in pref}
        want = cand >> b
        if any((h ^ want) in heads for h in heads):
            ans = cand
    return f'{ans}\n'
