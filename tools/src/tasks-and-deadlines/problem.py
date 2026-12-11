DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You have `n` tasks; task `i` takes `a[i]` time units and has deadline `d[i]`. You do all tasks one after another without breaks, in an order you choose, starting at time `0`. For each task you receive a reward of `d[i] - f[i]`, where `f[i]` is the time at which you finish it. The reward may be negative.

Find the maximum possible total reward.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `a[i]` and `d[i]`.

**Output**

One integer: the maximum total reward.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i], d[i] ≤ 10^6
'''

HINTS = ['The sum of deadlines is fixed, so you only need to minimise the sum of finishing times. Do the shortest tasks first.']

SAMPLES = [('3\n6 10\n8 15\n5 12\n', '2\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, hi_a, hi_d):
        return f'{n}\n' + '\n'.join(f'{rng.randint(1, hi_a)} {rng.randint(1, hi_d)}' for _ in range(n)) + '\n'
    n = 30000
    return [
        '1\n1 1\n', '1\n1000000 1\n', '2\n5 5\n5 5\n',
        case(6, 10, 30), case(50, 100, 3000), case(1000, 1000, 10**6),
        case(80000, 10**6, 10**6),
        f'{n}\n' + '\n'.join('1000000 1000000' for _ in range(n)) + '\n',
    ]
