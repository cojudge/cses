DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and a target sum `x`. Count how many subsets of the array have sum exactly `x`. Subsets are distinguished by the positions they choose, so equal values at different positions give different subsets. The empty subset has sum `0`.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` integers `t1, ..., tn`.

**Output**

Print the number of subsets whose sum is `x`.

**Constraints:**

- 1 ≤ n ≤ 40
- 1 ≤ x ≤ 10^9
- 1 ≤ ti ≤ 10^9
'''

HINTS = ['Split the array into two halves and enumerate all subset sums of each half (at most about 10^6 each).',
         'Sort one half\'s sums and, for each sum in the other half, count how many equal the needed complement.']

SAMPLES = [('4 5\n1 2 3 2\n', '3\n')]


def gen(rng):
    def fmt(values, target):
        return f'{len(values)} {target}\n' + ' '.join(map(str, values)) + '\n'

    small = [rng.randint(1, 1000) for _ in range(34)]
    chosen = [v for v in small if rng.random() < 0.5]
    planted_target = sum(chosen) or 1

    return [
        fmt([5], 5),
        fmt([5], 3),
        fmt([1] * 40, 20),
        fmt([1000000000] * 40, 1000000000),
        fmt(small, planted_target),
        fmt([rng.randint(1, 10) for _ in range(40)], 100),
    ]
