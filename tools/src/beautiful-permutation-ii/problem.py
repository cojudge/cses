DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
A permutation of `1, ..., n` is *beautiful* if no two adjacent elements differ by exactly `1`. Construct the lexicographically smallest beautiful permutation (comparing sequences element by element from the first position), or report that none exists. The lexicographically smallest permutation is unique when it exists.

**Input**

- The only line contains `n`.

**Output**

Print the lexicographically smallest beautiful permutation of `1, ..., n`, or `NO SOLUTION` if there is none.

**Constraints:**

- 1 ≤ n ≤ 10^6
'''

HINTS = ['Greedy works for most positions: take the smallest unused number that does not differ by 1 from the previous one. Only the last few positions ever need adjusting, depending on n modulo 5.']

SAMPLES = [('5\n', '1 3 5 2 4\n'), ('3\n', 'NO SOLUTION\n')]


def gen(rng):
    tests = [f'{n}\n' for n in (1, 2, 3, 4, 6, 7, 8, 9, 12, 13, 100, 1000)]
    # One large test.
    tests.append('30000\n')
    return tests
