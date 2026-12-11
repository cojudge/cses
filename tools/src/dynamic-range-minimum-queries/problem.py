DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
An array `x[1], x[2], ..., x[n]` changes over time. Process `q` operations of two kinds:

- `1 k u`: replace the value at position `k` with `u`.
- `2 a b`: report the smallest element at positions `a, ..., b`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines. Each line is either `1 k u` or `2 a b`.

**Output**

For every operation of the second kind, print the requested minimum on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Use a segment tree storing interval minima; an update refreshes one leaf and its ancestors.', 'Note a Fenwick tree does not work here because the minimum has no inverse operation for range queries with point updates.']

SAMPLES = [('8 4\n3 2 4 5 1 1 5 3\n2 1 4\n2 5 6\n1 2 3\n2 1 4\n', '2\n1\n3\n')]


def gen(rng):
    def case(n, q, hi):
        x = [rng.randint(1, hi) for _ in range(n)]
        lines = []
        for _ in range(q):
            if rng.random() < 0.5:
                lines.append(f'1 {rng.randint(1, n)} {rng.randint(1, hi)}\n')
            else:
                a, b = sorted((rng.randint(1, n), rng.randint(1, n)))
                lines.append(f'2 {a} {b}\n')
        return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + ''.join(lines)
    return [
        '1 3\n5\n2 1 1\n1 1 1000000000\n2 1 1\n',
        '4 5\n4 3 2 1\n1 4 100\n2 1 4\n1 1 100\n2 1 4\n2 3 3\n',
        '4 4\n1 2 3 4\n1 1 4\n1 1 4\n2 1 4\n2 1 1\n',
        '5 4\n7 7 7 7 7\n2 1 5\n1 3 7\n2 1 5\n2 3 3\n',
        case(10, 10, 20),
        case(8000, 8000, 100),
        '200000 200000\n' + ' '.join(['100'] * 200000) + '\n' + ('2 1 200000\n' * 200000),
    ]
