DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given a string of length `n` over uppercase letters `A`–`Z`, and `m` operations. In each operation, given positions `a` and `b` (1-indexed, in the current string), cut out the substring from `a` to `b` inclusive, close the gap, and append the cut-out piece at the end of the string. The length of the string never changes.

**Input**

- The first line contains `n` and `m`.
- The second line contains the string of length `n`.
- Each of the next `m` lines contains two integers `a` and `b` for one operation.

**Output**

Print the final string after all operations.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Rebuilding the string for every operation is quadratic; use a balanced binary tree keyed by position (implicit treap) with split and merge by size.',
         'One operation is two splits (at a - 1 and at b) and two merges: prefix + suffix + cut segment.']

SAMPLES = [('7 2\nAYBABTU\n3 5\n3 5\n', 'AYABTUB\n')]


def gen(rng):
    def fmt(s, ops):
        return f'{len(s)} {len(ops)}\n{s}\n' + ''.join(f'{a} {b}\n' for a, b in ops)

    def random_ops(n, m):
        ops = []
        for _ in range(m):
            a, b = sorted((rng.randint(1, n), rng.randint(1, n)))
            ops.append((a, b))
        return ops

    def random_string(n):
        return ''.join(rng.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=n))

    return [
        fmt('Z', [(1, 1), (1, 1), (1, 1)]),
        fmt('AAAAAA', [(1, 6), (2, 5), (1, 1), (6, 6)]),
        fmt('ABCDEFGH', [(1, 8), (8, 8), (1, 1), (3, 6)]),
        fmt(random_string(1000), random_ops(1000, 1000)),
        fmt(random_string(200000), random_ops(200000, 200000)),
    ]
