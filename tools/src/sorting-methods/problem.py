DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Given a permutation of `1, ..., n`, compute the minimum number of steps needed to sort it increasingly under each of these four operations:
1. swap two adjacent elements;
2. swap any two elements;
3. take any element out and move it to another position;
4. take any element and move it to the front of the array.

**Input**

- The first line contains `n`.
- The second line contains a permutation of `1, ..., n`.

**Output**

Print four integers: the minima for methods 1–4, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- the input is a permutation of `1, ..., n`
'''

HINTS = ['Method 1 is the inversion count. Method 2 is n minus the number of permutation cycles. Method 3 is n minus the longest increasing subsequence length. Method 4 keeps a suffix of the largest values that already appears in order.']

SAMPLES = [('8\n7 8 2 6 5 1 3 4\n', '20 6 5 6\n')]


def gen(rng):
    def make(perm):
        return f"{len(perm)}\n" + ' '.join(map(str, perm)) + "\n"

    tests = [
        make([7, 8, 2, 6, 5, 1, 3, 4]),
        make([1]),
        make([1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1]),
        make([2, 1]),
    ]
    perm = list(range(1, 1001))
    rng.shuffle(perm)
    tests.append(make(perm))
    # One large test.
    perm = list(range(1, 30001))
    rng.shuffle(perm)
    tests.append(make(perm))
    return tests
