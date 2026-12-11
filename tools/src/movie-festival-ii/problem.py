DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
In a movie festival `n` movies will be shown; movie `i` starts at time `a[i]` and ends at time `b[i]`. A club has `k` members. Each member watches movies one at a time and only completely, and a member may start a movie at the exact moment their previous movie ends. Different members may watch the same movie.

Find the maximum total number of movies the club members can watch. Each movie counts at most once.

**Input**

- The first line contains `n` and `k`.
- Each of the next `n` lines contains `a[i]` and `b[i]`.

**Output**

One integer: the maximum number of movies that can be watched.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ a[i] < b[i] ≤ 10^9
'''

HINTS = ['Process movies by end time. Give each movie to the member who became free as late as possible but not after the movie starts.']

SAMPLES = [('5 2\n1 5\n8 10\n3 6\n2 5\n6 9\n', '4\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, k, hi, maxlen):
        out = []
        for _ in range(n):
            a = rng.randint(1, hi - 1)
            b = min(hi, a + rng.randint(1, maxlen))
            out.append(f'{a} {b}')
        return f'{n} {k}\n' + '\n'.join(out) + '\n'
    n = 20000
    return [
        '1 1\n1 2\n', '3 1\n1 2\n2 3\n3 4\n', '3 3\n1 5\n1 5\n1 5\n', '4 2\n1 3\n1 3\n1 3\n3 5\n',
        case(10, 2, 20, 6), case(30, 3, 60, 10), case(500, 5, 600, 40),
        case(5000, 50, 10000, 100), case(5000, 1000, 10**6, 100),
        case(100000, 50000, 10**6, 1000),
    ]
