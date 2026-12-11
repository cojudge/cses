DIFFICULTY = 'Hard'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
List `A` consists of `n` positive integers, and list `B` contains the sums of all pairs of elements of `A` (there are `n(n-1)/2` such sums). Given `B`, reconstruct any list `A` producing it. If several answers exist, print any of them.

**Input**

- The first line contains `n`.
- The second line contains the `n(n-1)/2` integers of `B` (in any order).

**Output**

Print `n` positive integers forming a list `A` whose pairwise sums are exactly the given multiset `B`, in any order.

**Constraints:**

- 3 ≤ n ≤ 100
- a valid `A` with values between `1` and `10^9` exists
'''

HINTS = ['Sort B. For the sorted A, the two smallest sums are a0+a1 and a0+a2, and a1+a2 is some element v of B; trying candidates for v determines a0, after which the smallest remaining sum minus a0 gives the next element.']

SAMPLES = [('4\n4 4 4 6 6 6\n', '1 3 3 3\n')]


def gen(rng):
    def make(a):
        b = [a[i] + a[j] for i in range(len(a)) for j in range(i + 1, len(a))]
        rng.shuffle(b)
        return f"{len(a)}\n" + ' '.join(map(str, b)) + "\n"

    tests = [
        make([1, 2, 3]),
        make([1, 3, 3, 3]),
        make([5, 5, 9]),
        make([1000000000, 1000000000, 999999999]),
        make([7] * 50),
    ]
    tests.append(make([rng.randint(1, 10 ** 9) for _ in range(10)]))
    tests.append(make(list(range(1, 31))))
    # One maximum-size test.
    tests.append(make([rng.randint(1, 10 ** 9) for _ in range(100)]))
    return tests
