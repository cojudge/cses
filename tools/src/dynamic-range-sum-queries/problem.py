DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
An array `x[1], x[2], ..., x[n]` changes over time. Process `q` operations of two kinds:

- `1 k u`: replace the value at position `k` with `u`.
- `2 a b`: report the sum of the elements at positions `a, ..., b`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines. Each line is either `1 k u` or `2 a b`.

**Output**

For every operation of the second kind, print the requested sum on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i], u ≤ 10^9
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['A Fenwick (binary indexed) tree supports point updates and prefix sums in logarithmic time; a range sum is a difference of two prefixes.', 'An iterative segment tree storing interval sums works too.']

SAMPLES = [('8 4\n3 2 4 5 1 1 5 3\n2 1 4\n2 5 6\n1 3 1\n2 1 4\n', '14\n2\n11\n')]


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
        '3 4\n1000000000 1000000000 1000000000\n2 1 3\n1 2 1\n2 1 3\n2 2 2\n',
        '4 4\n1 2 3 4\n1 4 4\n1 4 4\n2 1 4\n2 4 4\n',
        case(10, 10, 20),
        case(1000, 1000, 100),
        case(200000, 200000, 10),
        '200000 200000\n' + ' '.join(['10'] * 200000) + '\n' + ('1 1 10\n2 1 200000\n' * 100000),
    ]
