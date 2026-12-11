DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
An array `x[1], x[2], ..., x[n]` changes over time. Process `q` operations of two kinds:

- `1 a b u`: increase every element at positions `a, ..., b` by `u`.
- `2 k`: report the current value at position `k`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines. Each line is either `1 a b u` or `2 k`.

**Output**

For every operation of the second kind, print the requested value on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Use a difference (Fenwick) array: a range add is +u at a and -u at b+1, and a point query is the prefix sum up to k.', 'A lazy segment tree also supports range adds and point queries.']

SAMPLES = [('8 3\n3 2 4 5 1 1 5 3\n2 4\n1 2 5 1\n2 4\n', '5\n6\n')]


def gen(rng):
    def case(n, q, hi):
        x = [rng.randint(1, hi) for _ in range(n)]
        lines = []
        for _ in range(q):
            if rng.random() < 0.5:
                a, b = sorted((rng.randint(1, n), rng.randint(1, n)))
                lines.append(f'1 {a} {b} {rng.randint(1, hi)}\n')
            else:
                lines.append(f'2 {rng.randint(1, n)}\n')
        return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + ''.join(lines)
    return [
        '1 5\n5\n2 1\n1 1 1 1000000000\n2 1\n1 1 1 1\n2 1\n',
        '4 6\n1 1 1 1\n1 1 4 10\n2 1\n2 4\n1 2 3 100\n2 2\n2 4\n',
        '4 5\n10 20 30 40\n1 3 3 5\n2 3\n2 2\n1 1 2 1\n2 1\n',
        '3 4\n1000000000 1000000000 1000000000\n1 1 3 1000000000\n1 1 3 1000000000\n2 2\n2 1\n',
        case(10, 10, 20),
        case(8000, 8000, 100),
        '200000 200000\n' + ' '.join(['0'] * 200000) + '\n' + ('1 1 200000 1\n' * 200000),
    ]
