DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A book shop sells `n` different books. Book `i` costs `h[i]`, has `s[i]` pages, and there are `k[i]` copies of it. You may spend at most `x` in total and may buy several copies of the same book, up to the available number. What is the maximum number of pages you can buy?

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `h[1], ..., h[n]`: the prices.
- The third line contains `n` integers `s[1], ..., s[n]`: the numbers of pages.
- The fourth line contains `n` integers `k[1], ..., k[n]`: the numbers of copies.

**Output**

- Print the maximum number of pages.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x ≤ 10^5
- 1 ≤ h[i], s[i], k[i] ≤ 1000
'''

HINTS = ['Split each bounded multiplicity into bundles of 1, 2, 4, ... copies (binary splitting) and run a 0/1 knapsack over the bundles.']

SAMPLES = [('3 10\n2 6 3\n8 5 4\n3 5 2\n', '28\n')]


def gen(rng):
    def make(n, x, h, s, k):
        return (
            f"{n} {x}\n"
            + ' '.join(map(str, h)) + "\n"
            + ' '.join(map(str, s)) + "\n"
            + ' '.join(map(str, k)) + "\n"
        )

    tests = [
        make(3, 10, [2, 6, 3], [8, 5, 4], [3, 5, 2]),
        make(1, 5, [10], [100], [3]),
        make(1, 10, [3], [7], [1000]),
        make(4, 20, [5, 5, 5, 5], [1, 2, 3, 4], [2, 2, 2, 2]),
        make(10, 100, [rng.randint(1, 50) for _ in range(10)],
             [rng.randint(1, 50) for _ in range(10)],
             [rng.randint(1, 20) for _ in range(10)]),
        make(100, 1000, [rng.randint(1, 1000) for _ in range(100)],
             [rng.randint(1, 1000) for _ in range(100)],
             [rng.randint(1, 1000) for _ in range(100)]),
    ]
    # One maximum-size test.
    tests.append(make(100, 100000, [rng.randint(1, 1000) for _ in range(100)],
                      [rng.randint(1, 1000) for _ in range(100)],
                      [rng.randint(1, 1000) for _ in range(100)]))
    return tests
