DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A street runs from position `0` to position `x`. Initially there are no traffic lights. Then `n` traffic lights are added one after another; the `i`-th is placed at position `p[i]` (all positions are distinct).

After each addition, print the length of the longest stretch of street (between two neighbouring lights, or a light and an end of the street) that contains no traffic light.

**Input**

- The first line contains `x` and `n`.
- The second line contains `n` distinct integers `p[1], ..., p[n]`.

**Output**

`n` integers on one line: the longest light-free stretch after each addition.

**Constraints:**

- 1 ≤ x ≤ 10^9
- 1 ≤ n ≤ min(x - 1, 2·10^5)
- 0 < p[i] < x
'''

HINTS = ['Adding lights splits segments, which is awkward to track. Process the additions in reverse: removing a light merges two segments, and the maximum only grows.']

SAMPLES = [('8 3\n3 6 2\n', '5 3 3\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(x, n):
        return f'{x} {n}\n{line(rng.sample(range(1, x), n))}\n'
    return [
        '2 1\n1\n', '3 2\n1 2\n', '3 2\n2 1\n', case(10, 9), case(20, 5), case(100, 30),
        case(1000, 500),
        case(10**6, 30000),
    ]
