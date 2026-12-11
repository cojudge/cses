DIFFICULTY = 'Hard'
COMPARE = 'tokens'
TIME_LIMIT_MS = 2000

STATEMENT = '''
Bubble sort repeatedly scans the array from left to right, swapping any adjacent pair that is out of order (the left element is greater than the right one). Given the initial array and a number `k` of rounds, print the array after exactly `k` rounds (or fewer if it becomes sorted earlier).

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the array after `k` bubble sort rounds.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ k ≤ 10^9
- 1 ≤ x[i] ≤ 10^9
'''

HINTS = ['In k rounds an element can move left at most k positions. Process elements in increasing value order (stable for ties) and assign each the earliest still-free position at least initial_position - k.']

SAMPLES = [('5 2\n3 2 4 1 4\n', '2 1 3 4 4\n')]


def gen(rng):
    def make(n, k, xs):
        return f"{n} {k}\n" + ' '.join(map(str, xs)) + "\n"

    tests = [
        make(5, 2, [3, 2, 4, 1, 4]),
        make(5, 0, [3, 2, 4, 1, 4]),
        make(5, 100, [3, 2, 4, 1, 4]),
        make(1, 10, [42]),
        make(6, 1, [6, 5, 4, 3, 2, 1]),
    ]
    tests.append(make(1000, rng.randint(0, 100), [rng.randint(1, 1000) for _ in range(1000)]))
    # One large test.
    tests.append(make(60000, 10 ** 9, list(range(60000, 0, -1))))
    return tests
