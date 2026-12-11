DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A restaurant had `n` customers today. Customer `i` arrived at time `a[i]` and left at time `b[i]`. All `2n` arrival and leaving times are distinct.

Find the largest number of customers that were in the restaurant at the same moment.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `a[i]` and `b[i]`.

**Output**

One integer: the maximum number of customers present simultaneously.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] < b[i] ≤ 10^9
- All arrival and leaving times are distinct.
'''

HINTS = ['Turn every customer into two events (arrival +1, leaving -1), sort the events by time and track the running total.']

SAMPLES = [('3\n5 8\n2 4\n3 9\n', '2\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, hi):
        times = rng.sample(range(1, hi + 1), 2 * n)
        out = []
        for i in range(n):
            a, b = times[2 * i], times[2 * i + 1]
            out.append(f'{min(a, b)} {max(a, b)}')
        return f'{n}\n' + '\n'.join(out) + '\n'
    def nested(n):
        return f'{n}\n' + '\n'.join(f'{i + 1} {2 * n - i}' for i in range(n)) + '\n'
    def sequential(n):
        return f'{n}\n' + '\n'.join(f'{2 * i + 1} {2 * i + 2}' for i in range(n)) + '\n'
    return [
        '1\n1 2\n', '2\n1 2\n3 4\n', nested(5), sequential(6),
        case(8, 30), case(20, 50), case(1000, 10**9),
        case(80000, 10**6),
    ]
