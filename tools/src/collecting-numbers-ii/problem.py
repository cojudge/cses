DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given an array that contains each integer from `1` to `n` exactly once. The numbers are collected in the order `1, 2, ..., n`: in one round you walk through the array from left to right and pick up the next needed number whenever you meet it.

You will perform `m` operations. Each operation swaps the elements at positions `a` and `b`. After each operation, print how many rounds are needed to collect all the numbers in the current array.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers: the initial array, a permutation of `1..n`.
- Each of the next `m` lines contains `a` and `b`: the positions to swap.

**Output**

`m` integers, one per line: the number of rounds after each swap.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ a, b ≤ n
'''

HINTS = ['The number of rounds is one plus the number of values k with pos[k+1] < pos[k]. A swap changes only a few such pairs, so update just those.']

SAMPLES = [('5 3\n4 2 1 5 3\n2 3\n1 5\n2 3\n', '2\n3\n4\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, m, adjacent=False):
        p = list(range(1, n + 1))
        rng.shuffle(p)
        ops = []
        for _ in range(m):
            if adjacent and n > 1 and rng.random() < 0.5:
                # swap the positions of two consecutive values
                idx = {v: i for i, v in enumerate(p)}
                v = rng.randint(1, n - 1)
                a, b = idx[v] + 1, idx[v + 1] + 1
            else:
                a, b = rng.randint(1, n), rng.randint(1, n)
            p[a - 1], p[b - 1] = p[b - 1], p[a - 1]
            ops.append(f'{a} {b}')
        return f'{n} {m}\n{line(p)}\n' + '\n'.join(ops) + '\n'
    def fast(n, m):
        # no consecutive-value shortcut: keep generation O(n + m)
        p = list(range(1, n + 1))
        rng.shuffle(p)
        ops = [f'{rng.randint(1, n)} {rng.randint(1, n)}' for _ in range(m)]
        return f'{n} {m}\n{line(p)}\n' + '\n'.join(ops) + '\n'
    return [
        '1 1\n1\n1 1\n', '2 2\n1 2\n1 2\n1 2\n', '3 3\n1 2 3\n1 1\n1 2\n2 3\n',
        case(6, 10, True), case(10, 30, True), case(100, 300, True), case(1000, 2000, True),
        case(2000, 5000, True), fast(100000, 100000),
    ]
