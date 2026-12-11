DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You maintain a list of arrays, all of length `n`. Initially the list contains a single array. Process `q` queries of three kinds:

- `1 k a x`: in array `k`, set the value at position `a` to `x`;
- `2 k a b`: print the sum of positions `a..b` of array `k`;
- `3 k`: append a copy of array `k` to the end of the list (it gets the next free number).

Arrays are numbered `1, 2, 3, ...` in the order they were added. A copy is independent: later changes to either array do not affect the other.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `t[1], ..., t[n]`: the initial array.
- Each of the next `q` lines contains a query in one of the formats above. Every query refers to an existing array.

**Output**

For each query of the second kind, print the sum.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i], x ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['Copying an array element by element is too slow. Use a persistent segment tree: every array is just a pointer to a root.',
         'A copy reuses the same root; a point update creates O(log n) new nodes along one path and leaves the old version intact.']

SAMPLES = [('5 6\n2 3 1 2 5\n3 1\n2 1 1 5\n2 2 1 5\n1 2 2 5\n2 1 1 5\n2 2 1 5\n', '13\n13\n13\n15\n')]


def case(rng, n, q, vmax, copy_p=0.15):
    x = [rng.randint(1, vmax) for _ in range(n)]
    arrays = 1
    lines = []
    for _ in range(q):
        r = rng.random()
        k = rng.randint(1, arrays)
        if r < copy_p:
            lines.append(f'3 {k}')
            arrays += 1
        elif r < copy_p + 0.4:
            lines.append(f'1 {k} {rng.randint(1, n)} {rng.randint(1, vmax)}')
        else:
            a = rng.randint(1, n)
            lines.append(f'2 {k} {a} {rng.randint(a, n)}')
    return f'{n} {q}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 4\n7\n3 1\n1 2 1 9\n2 1 1 1\n2 2 1 1\n',
            case(rng, 5, 30, 10), case(rng, 50, 300, 1000), case(rng, 1000, 2000, 100),
            case(rng, 2000, 1500, 5, copy_p=0.4), case(rng, 2000, 2000, 100),
            case(rng, 6000, 6000, 100),
            '200000 200000\n' + ' '.join(['1'] * 200000) + '\n' + ('2 1 1 200000\n' * 200000)]
