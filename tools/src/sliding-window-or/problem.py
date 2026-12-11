DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, compute the bitwise or of its elements. To keep the output small, print only the bitwise xor of all these window results.

The array is too large to be given directly. It is produced by a generator from four parameters `x`, `a`, `b`, `c`:

- `x[1] = x`
- `x[i] = (a · x[i−1] + b) mod c` for `i = 2, 3, ..., n`

Note that `x[1]` is not reduced modulo `c`.

**Input**

- The first line contains `n` and `k`.
- The second line contains `x`, `a`, `b` and `c`.

**Output**

Print the xor of the window ors over all `n − k + 1` windows.

**Constraints:**

- 1 ≤ k ≤ n ≤ 10^7
- 0 ≤ x, a, b ≤ 10^9
- 1 ≤ c ≤ 10^9
'''

HINTS = ['Or cannot be undone, so a plain running value does not work.', 'Split the array into blocks of length k: each window is a suffix of one block plus a prefix of the next. Alternatively simulate a queue with two stacks that store running ors.']

SAMPLES = [('8 5\n3 7 1 11\n', '4\n')]


def params(n, k, x, a, b, c):
    return f'{n} {k}\n{x} {a} {b} {c}\n'


def gen(rng):
    return [
        params(1, 1, 0, 0, 0, 1),
        params(1, 1, 10**9, 10**9, 10**9, 10**9),
        params(6, 6, 10**9, 10**9, 10**9, 10**9),       # products near 10^18
        params(10, 3, 10**9, 5, 3, 1),                  # c = 1: only x[1] is non-zero (and huge)
        params(20, 4, 7, 0, 999999999, 10**9),          # a = 0
        params(1000, 1, rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(1, 10**9)),
        params(3000, 117, rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(1, 1000)),
        params(100000, 99999, rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(1, 10**9)),
        params(200000, 2, 5, 1103515245, 12345, 2**30 - 1),   # small windows: ors really vary
        params(10**7, 5 * 10**6 + 2, 123456789, 987654321, 55555, 999999937),  # odd number of windows
    ]
