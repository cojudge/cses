DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A hotel has `n` customers. Customer `i` arrives on day `a[i]` and leaves on day `b[i]`, and needs a room for all days from `a[i]` to `b[i]` inclusive. Two customers can share a room only if their stays do not overlap at all: the second one must arrive strictly after the first one has left.

Find the minimum number of rooms needed and an assignment of a room to every customer.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `a[i]` and `b[i]`.

**Output**

- The first line contains `k`, the minimum number of rooms.
- The second line contains `n` integers: the room number (from `1` to `k`) of each customer, in input order.

If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ b[i] ≤ 10^9
'''

HINTS = ['Process customers by arrival day and keep a min-heap of (departure day, room). If the earliest departure is before the new arrival, reuse that room; otherwise open a new one.']

SAMPLES = [('3\n1 2\n2 4\n4 4\n', '2\n1 2 1\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, hi, maxlen):
        out = []
        for _ in range(n):
            a = rng.randint(1, hi)
            b = min(hi, a + rng.randint(0, maxlen))
            out.append(f'{a} {b}')
        return f'{n}\n' + '\n'.join(out) + '\n'
    n = 200000
    return [
        '1\n5 5\n', '3\n1 1\n1 1\n1 1\n', '3\n1 2\n3 4\n5 6\n', '3\n1 3\n2 2\n3 5\n',
        case(8, 12, 4), case(30, 40, 8), case(500, 600, 30), case(5000, 3000, 20),
        case(150000, 1000, 1000),
    ]
