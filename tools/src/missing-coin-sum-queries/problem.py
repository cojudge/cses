DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You have `n` coins numbered `1, 2, ..., n`; coin `i` has positive value `x[i]`. Answer `q` queries: if you may use only coins `a, a+1, ..., b` (each at most once), what is the smallest positive sum you cannot pay exactly?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the smallest sum that cannot be formed.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Recall the classic: process coins in increasing order; if all sums 0..s are reachable and the next coin is at most s + 1, then all sums 0..s + coin are reachable.',
         'Group coin values by powers of two. If the smallest coin of the group [2^j, 2^(j+1)) in the range is at most s + 1, the whole group can be added at once. So 30 groups, each needing a range minimum and a range sum.']

SAMPLES = [('5 3\n2 9 1 2 7\n2 4\n4 4\n1 5\n', '4\n1\n6\n')]


def fmt(x, lines):
    return f'{len(x)} {len(lines)}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def ranges(rng, n, q):
    out = []
    for _ in range(q):
        a = rng.randint(1, n)
        out.append(f'{a} {rng.randint(a, n)}')
    return out


def mixed(rng, n):
    """Values spread over all magnitudes so that the answers vary a lot."""
    out = []
    for _ in range(n):
        e = rng.randint(0, 29)
        out.append(rng.randint(1 << e, min(10**9, (2 << e) - 1)) if rng.random() < 0.8 else 1)
    return out


def gen(rng):
    tests = ['1 1\n1\n1 1\n', '1 1\n2\n1 1\n', fmt([1, 2, 4, 8, 16, 32], ranges(rng, 6, 15)),
             fmt([1, 2, 4, 8, 17, 33], ranges(rng, 6, 15))]
    tests.append(fmt([rng.randint(1, 5) for _ in range(10)], ranges(rng, 10, 30)))
    tests.append(fmt(mixed(rng, 1000), ranges(rng, 1000, 1000)))
    tests.append(fmt([rng.randint(1, 100) for _ in range(2000)], ranges(rng, 2000, 1500)))
    tests.append(fmt([1] * 6000, ranges(rng, 6000, 6000)))
    tests.append(fmt([1] * 200000, ['1 200000'] * 200000))
    tests.append(fmt([2**(i % 30) if i % 7 else 1 for i in range(6000)], ranges(rng, 6000, 4000)
                     + [f'1 {rng.randint(4000, 6000)}' for _ in range(4000)]))
    return tests
