DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` houses on a street, numbered `1, 2, ..., n`. The distance between houses `a` and `b` is `|a - b|`. House `i` has `c[i]` children living in it.

Build `k` schools, each placed in some house. Every child walks to the nearest school. Find the minimum possible total walking distance (summed over all children) over all choices of the `k` school houses.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `c1, ..., cn`.

**Output**

Print the minimum total walking distance.

**Constraints:**

- 1 ≤ k ≤ n ≤ 3000
- 1 ≤ ci ≤ 10^9
'''

HINTS = ['Schools serve contiguous blocks of houses, and each block\'s cost is minimized at a weighted median of its children counts.',
         'Prefix sums of c and of c·i give any block\'s cost in O(1); the DP over blocks has monotone optima, so divide and conquer optimization applies.']

SAMPLES = [('6 2\n2 7 1 4 6 4\n', '11\n')]


def gen(rng):
    def fmt(k, values):
        return f'{len(values)} {k}\n' + ' '.join(map(str, values)) + '\n'

    def random_values(n, hi):
        return [rng.randint(1, hi) for _ in range(n)]

    return [
        fmt(1, [1000000000]),
        fmt(5, [3, 1, 4, 1, 5]),
        fmt(1, [5, 1, 9, 2, 6, 5, 3]),
        fmt(10, random_values(100, 1000000000)),
        fmt(500, random_values(1000, 1000)),
        fmt(1500, random_values(3000, 1000000000)),
    ]
