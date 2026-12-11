DIFFICULTY = 'Medium'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Bubble sort repeatedly scans the array from left to right, swapping any adjacent pair that is out of order (the left element is greater than the right one). Each such full scan is a *round*. Given the initial array, how many rounds does bubble sort need to finish sorting it (a round with no swaps is not counted)?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the number of rounds needed.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['In one round an element moves left at most one position, so for each element count how many greater elements stand before it: the maximum of those counts is the answer.']

SAMPLES = [('5\n3 2 4 1 4\n', '3\n')]


def gen(rng):
    def make(xs):
        return f"{len(xs)}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make([3, 2, 4, 1, 4]),
        make([1]),
        make([1, 2, 3, 4, 5]),
        make([5, 4, 3, 2, 1]),
        make([2, 2, 2, 2]),
        make([1, 3, 2, 3, 1]),
    ]
    tests.append(make([rng.randint(1, 1000) for _ in range(1000)]))
    # One maximum-size test: a decreasing array needs n-1 rounds.
    tests.append(make(list(range(80000, 0, -1))))
    return tests
