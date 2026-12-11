DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given `n` sticks with positive integer lengths. Making a cut splits one stick into two positive-integer-length pieces. After exactly `k` cuts there are `n + k` pieces. For each `k = 1, ..., m`, find the smallest possible value of (longest piece − shortest piece) over all ways to make exactly `k` cuts. It is guaranteed that `m` cuts are possible.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `a1, ..., an`: the stick lengths.

**Output**

Print `m` integers: for each `k = 1, ..., m`, the minimum possible difference, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ ai ≤ 10^9
'''

HINTS = ['For pieces confined to a window [L, R], stick a can be cut into any number of pieces between ceil(a/R) and floor(a/L) (when that interval is nonempty), so achievable cut totals form one interval.',
         'Sweep candidate windows by increasing width R - L (with L from the values of floor(a/t)) and record every k first covered by a window of that width using the interval endpoints.']

SAMPLES = [('3 3\n7 3 2\n', '2 1 2\n')]


def gen(rng):
    def fmt(values, m):
        return f'{len(values)} {m}\n' + ' '.join(map(str, values)) + '\n'

    def random_values(n, hi):
        return [rng.randint(1, hi) for _ in range(n)]

    return [
        fmt([5], 4),
        fmt([1000000000], 100000),
        fmt([7, 3, 2], 3),
        fmt([10, 10, 10], 6),
        fmt([1000000000] * 1000, 200000),
        fmt(random_values(1000, 1000000000), 20000),
    ]
