DIFFICULTY = 'Medium'
COMPARE = 'checker'
TIME_LIMIT_MS = 2000

STATEMENT = '''
You are given two permutations `a` and `b` of `1, ..., n` with `a[i] != b[i]` for every position `i`. Create a third permutation `c` of `1, ..., n` such that `c[i] != a[i]` and `c[i] != b[i]` for every position `i`. If there are several answers, print any of them.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]`.

**Output**

Print `n` integers `c[1], ..., c[n]`, or `IMPOSSIBLE` if no such permutation exists.

**Constraints:**

- 2 ≤ n ≤ 10^5
- `a` and `b` are permutations of `1, ..., n` with `a[i] != b[i]` for all `i`
'''

HINTS = ['Relabel positions by their `a` value so `a` becomes the identity and `b` becomes a derangement d. A predecessor shift along the cycles of d works, except for 2-cycles, which need a small fix.']

SAMPLES = [('5\n1 3 2 5 4\n4 1 3 2 5\n', '3 2 5 4 1\n')]


def gen(rng):
    def make_pair(n):
        a = list(range(1, n + 1))
        rng.shuffle(a)
        while True:
            b = list(range(1, n + 1))
            rng.shuffle(b)
            if all(x != y for x, y in zip(a, b)):
                return a, b

    def fmt(n, a, b):
        return f"{n}\n" + ' '.join(map(str, a)) + "\n" + ' '.join(map(str, b)) + "\n"

    tests = [
        fmt(2, [1, 2], [2, 1]),                    # impossible
        fmt(3, [1, 2, 3], [2, 3, 1]),
        fmt(3, [1, 2, 3], [3, 1, 2]),
        fmt(4, [1, 2, 3, 4], [4, 3, 2, 1]),
        fmt(5, [1, 3, 2, 5, 4], [4, 1, 3, 2, 5]),  # sample
    ]
    for n in (10, 100, 1000):
        a, b = make_pair(n)
        tests.append(fmt(n, a, b))
    # Exactly one 2-cycle in the relabelled derangement (with a the
    # identity, b itself is that derangement): (1 2)(3 4 ... n).
    n = 1000
    a = list(range(1, n + 1))
    b = [2, 1] + list(range(4, n + 1)) + [3]
    tests.append(fmt(n, a, b))
    # One large test.
    a, b = make_pair(100000)
    tests.append(fmt(100000, a, b))
    return tests
