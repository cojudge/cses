DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are given an array of `n` integers and `m` updates. Each update changes one value. After every update, print the maximum sum of a contiguous subarray of the whole array. The empty subarray (sum 0) is allowed, so the answer is never negative.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `m` lines contains two integers `k` and `x`: the value at position `k` becomes `x`.

**Output**

After each update, print the maximum subarray sum.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- -10^9 ≤ x[i], x ≤ 10^9
- 1 ≤ k ≤ n
'''

HINTS = ['Store in each segment tree node: total sum, best prefix, best suffix and best subarray of its range.',
         'Best of a merged range = max(best of left, best of right, suffix of left + prefix of right).']

SAMPLES = [('5 3\n1 2 -3 5 -1\n2 6\n3 1\n2 -2\n', '9\n13\n6\n')]


def case(rng, n, m, lo, hi):
    x = [rng.randint(lo, hi) for _ in range(n)]
    lines = [f'{rng.randint(1, n)} {rng.randint(lo, hi)}' for _ in range(m)]
    return f'{n} {m}\n' + ' '.join(map(str, x)) + '\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 2\n-3\n1 -7\n1 4\n', case(rng, 6, 10, -10, -1), case(rng, 10, 30, -10, 10),
            case(rng, 300, 1000, -100, 100), case(rng, 2000, 2000, -5, 5),
            case(rng, 2000, 2000, -100, 100), case(rng, 6000, 6000, -10, 10),
            '200000 200000\n' + ' '.join(['1'] * 200000) + '\n' + ('1 -1\n' * 200000)]
