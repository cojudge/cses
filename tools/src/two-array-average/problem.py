DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
You are given two arrays `a` and `b` of length `n`. Select a non-empty prefix of each array (prefix sizes `i` and `j`, both at least 1). The value of the selection is the average of all selected numbers, `(a[1] + ... + a[i] + b[1] + ... + b[j]) / (i + j)`. Find prefix sizes maximizing this average.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a1, ..., an`.
- The third line contains `n` integers `b1, ..., bn`.

**Output**

Print two integers: the chosen prefix sizes `i j`. Any optimal pair may be printed; the achieved average is compared with the optimum within an absolute or relative tolerance of `10^-6`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ ai, bi ≤ 10^9
'''

HINTS = ['For a candidate average λ, check feasibility by maximizing (prefixA[i] - λ·i) + (prefixB[j] - λ·j) over i, j independently; the maximum average is the largest λ with value at least 0.',
         'Binary search λ and recover the argmax prefix sizes at the optimum.']

SAMPLES = [('4\n1 5 5 2\n3 1 3 1\n', '3 1\n')]


def gen(rng):
    def fmt(a, b):
        return f'{len(a)}\n' + ' '.join(map(str, a)) + '\n' + ' '.join(map(str, b)) + '\n'

    def random_values(n, hi):
        return [rng.randint(1, hi) for _ in range(n)]

    return [
        fmt([5], [7]),
        fmt([1, 100], [100, 1]),
        fmt([10] * 1000, [1] * 1000),
        fmt(random_values(1000, 1000000000), random_values(1000, 1000000000)),
        fmt(random_values(50000, 1000), random_values(50000, 1000)),
    ]
