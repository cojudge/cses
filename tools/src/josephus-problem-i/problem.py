DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
`n` children numbered `1` to `n` stand in a circle in this order. Starting with child `1`, every second child is removed: child `2` leaves first, then child `4`, and so on, continuing around the circle (the circle closes up as children leave) until nobody is left.

Print the numbers of the children in the order in which they are removed.

**Input**

A single integer `n`.

**Output**

`n` integers: the removal order.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
'''

HINTS = ['Keep the children in a queue: move the front child to the back (skipped), then remove the next one.']

SAMPLES = [('7\n', '2 4 6 1 5 3 7\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    return [f'{n}\n' for n in (1, 2, 3, 4, 5, 6, 8, 10, 17, 100, 1000, 10000, 300000)]
