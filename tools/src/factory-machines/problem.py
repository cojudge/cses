DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A factory has `n` machines that work at the same time. Machine `i` needs `k[i]` seconds to make one product. Find the minimum number of seconds needed to make `t` products in total.

**Input**

- The first line contains `n` and `t`.
- The second line contains `n` integers `k[1], ..., k[n]`.

**Output**

One integer: the minimum time needed to make `t` products.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ t ≤ 10^9
- 1 ≤ k[i] ≤ 10^9
'''

HINTS = ['Binary search the answer T: in T seconds machine i makes floor(T / k[i]) products. Find the smallest T with total at least t.']

SAMPLES = [('3 7\n3 2 5\n', '8\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    B = 10**9
    n = 30000
    return [
        '1 1\n1\n', f'1 {B}\n{B}\n', f'1 {B}\n1\n', '3 7\n3 2 5\n', '2 1000000000\n1000000000 999999999\n',
        f'5 20\n{line(ints(rng, 5, 1, 10))}\n', f'100 1000\n{line(ints(rng, 100, 1, 1000))}\n',
        f'10000 {B}\n{line(ints(rng, 10000, 1, 10**6))}\n',
        f'{n} {B}\n{line(ints(rng, n, 1, 10**6))}\n',
        f'{n} {B}\n{line([B] * n)}\n',
    ]
