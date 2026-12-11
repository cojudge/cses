DIFFICULTY = 'Easy'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
There are `n` applicants and `m` free apartments. Applicant `i` wants an apartment of size about `a[i]` and will accept any apartment whose size `s` satisfies `|a[i] - s| ≤ k`. Each apartment can be given to at most one applicant, and each applicant gets at most one apartment.

Find the largest number of applicants that can be housed.

**Input**

- The first line contains `n`, `m` and `k`.
- The second line contains `n` integers `a[1], ..., a[n]`: the desired sizes.
- The third line contains `m` integers `b[1], ..., b[m]`: the sizes of the apartments.

**Output**

One integer: the maximum number of applicants that get an apartment.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 0 ≤ k ≤ 10^9
- 1 ≤ a[i], b[j] ≤ 10^9
'''

HINTS = ['Sort both lists and sweep them with two pointers, always trying to match the smallest unmatched applicant with the smallest usable apartment.']

SAMPLES = [('4 3 5\n60 45 80 60\n30 60 75\n', '2\n')]

def ints(rng, n, lo, hi):
    return [rng.randint(lo, hi) for _ in range(n)]


def line(a):
    return ' '.join(map(str, a))


def gen(rng):
    def case(n, m, k, hi):
        return f'{n} {m} {k}\n{line(ints(rng, n, 1, hi))}\n{line(ints(rng, m, 1, hi))}\n'
    tests = ['1 1 0\n5\n5\n', '1 1 0\n5\n6\n', '3 3 1000000000\n1 1 1\n1000000000 1000000000 1000000000\n']
    for _ in range(4):
        tests.append(case(rng.randint(1, 10), rng.randint(1, 10), rng.randint(0, 5), 20))
    tests.append(case(1000, 1500, 3, 5000))
    tests.append(case(80000, 80000, 100, 10**6))
    return tests
