DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` books, and book `i` takes `t[i]` time to read. Two people, Kotivalo and Justiina, must each read every book. Each person reads one book at a time, and a person may not stop in the middle of a book. The two of them also cannot read the same book at the same moment, but they may read the books in any order and may wait.

Find the minimum total time until both have read all the books.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `t[1], ..., t[n]`.

**Output**

One integer: the minimum total time.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ t[i] ≤ 10^9
'''

HINTS = ['Each person needs sum(t) in total. If one book is longer than all the others combined, the other reader has to wait for it.']

SAMPLES = [('3\n2 8 3\n', '16\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    B = 10**9
    n = 30000
    return [
        '1\n5\n', '2\n3 3\n', '2\n1 10\n', '3\n5 5 5\n', '4\n1 1 1 100\n',
        f'6\n{line(ints(rng, 6, 1, 20))}\n', f'1000\n{line(ints(rng, 1000, 1, 1000))}\n',
        f'20000\n{line(ints(rng, 20000, 1, 10**6))}\n', f'{n}\n{line([B] * n)}\n',
        f'{n}\n{line([B] + [1] * (n - 1))}\n',
    ]
