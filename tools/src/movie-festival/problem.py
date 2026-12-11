DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
In a movie festival `n` movies will be shown. Movie `i` starts at time `a[i]` and ends at time `b[i]`. You can watch a movie only completely, and you can only watch one movie at a time. A movie that ends at time `t` does not conflict with one that starts at time `t`.

Find the maximum number of movies you can watch.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `a[i]` and `b[i]`.

**Output**

One integer: the maximum number of movies you can watch.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] < b[i] ≤ 10^9
'''

HINTS = ['Among the movies you can still pick, the one that ends earliest leaves the most room for the rest. Sort by end time.']

SAMPLES = [('3\n3 5\n4 9\n5 8\n', '2\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, hi, maxlen):
        out = []
        for _ in range(n):
            a = rng.randint(1, hi - 1)
            b = min(hi, a + rng.randint(1, maxlen))
            out.append(f'{a} {b}')
        return f'{n}\n' + '\n'.join(out) + '\n'
    return [
        '1\n1 2\n', '3\n1 5\n1 5\n1 5\n', '3\n1 2\n2 3\n3 4\n',
        case(8, 20, 6), case(30, 60, 10), case(500, 1000, 50),
        f'80000\n' + '\n'.join(f'{2*i+1} {2*i+2}' for i in range(80000)) + '\n',
    ]
