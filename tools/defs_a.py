"""Problems 1-8: Weird Algorithm .. Two Sets."""


def ints(s):
    return list(map(int, s.split()))


# 1. Weird Algorithm ---------------------------------------------------------

def weird_solve(inp):
    n = int(inp)
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        seq.append(n)
    return ' '.join(map(str, seq)) + '\n'


def weird_gen(rng):
    # 113383 and 837799 push values past 2^31; 837799 has the longest chain below 10^6.
    fixed = [1, 2, 7, 27, 113383, 837799, 999999, 1000000]
    return [f'{n}\n' for n in fixed + [rng.randint(1, 10**6) for _ in range(4)]]


WEIRD = dict(
    slug='weird-algorithm', cses=1068, title='Weird Algorithm',
    statement='''
Start from a positive integer `n` and repeat the following step until `n` becomes 1:

- if `n` is even, replace it with `n / 2`;
- if `n` is odd, replace it with `3n + 1`.

Print every value that `n` takes, starting with the original one and ending with 1.

**Input**

A single integer `n`.

**Output**

All values of `n` during the process, separated by spaces, on one line.

**Constraints:**

- 1 ≤ n ≤ 10^6
''',
    hints=['Just simulate it. Intermediate values can exceed 2^31, so use a 64-bit integer type.'],
    samples=[('3\n', '3 10 5 16 8 4 2 1\n')],
    gen=weird_gen, solve=weird_solve,
)


# 2. Missing Number ----------------------------------------------------------

def missing_solve(inp):
    a = ints(inp)
    n = a[0]
    return f'{n * (n + 1) // 2 - sum(a[1:])}\n'


def missing_gen(rng):
    tests = []
    for n in [2, 2, 3, 10, 1000]:
        perm = list(range(1, n + 1))
        rng.shuffle(perm)
        miss = rng.choice([1, n, rng.randint(1, n)])
        rest = [x for x in perm if x != miss]
        tests.append(f'{n}\n' + ' '.join(map(str, rest)) + '\n')
    # large tests with missing = n (worst case for a presence-scan brute force)
    n = 200000
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    rest = [x for x in perm if x != n]
    tests.append(f'{n}\n' + ' '.join(map(str, rest)) + '\n')
    # structured version: sorted 1..n-1 (missing n); compresses well
    tests.append('200000\n' + ' '.join(map(str, range(1, 200000))) + '\n')
    return tests


MISSING = dict(
    slug='missing-number', cses=1083, title='Missing Number',
    statement='''
You are given all integers from 1 to `n` except one, in some order. Find the number that is missing.

**Input**

- The first line contains `n`.
- The second line contains `n − 1` distinct integers between 1 and `n`.

**Output**

The missing number.

**Constraints:**

- 2 ≤ n ≤ 2·10^5
''',
    hints=['Compare the sum of 1..n with the sum of the given numbers (watch out for overflow), or use XOR.'],
    samples=[('5\n2 3 1 5\n', '4\n')],
    gen=missing_gen, solve=missing_solve,
)


# 3. Repetitions -------------------------------------------------------------

def rep_solve(inp):
    s = inp.split()[0]
    best = cur = 1
    for i in range(1, len(s)):
        cur = cur + 1 if s[i] == s[i - 1] else 1
        if cur > best:
            best = cur
    return f'{best}\n'


def rep_gen(rng):
    tests = ['A\n', 'ACGT\n', 'GGGGGGGG\n']
    tests.append(''.join(rng.choice('ACGT') for _ in range(1000)) + '\n')
    tests.append('T' * 10**6 + '\n')
    s = [rng.choice('ACGT') for _ in range(200000)]
    s[100000:100037] = ['C'] * 37
    tests.append(''.join(s) + '\n')
    tests.append('AC' * 500000 + '\n')
    s = ''.join(rng.choice('AC') for _ in range(199990)) + 'G' * 10
    tests.append(s + '\n')  # longest run at the very end
    return tests


REPETITIONS = dict(
    slug='repetitions', cses=1069, title='Repetitions',
    statement='''
You are given a DNA sequence: a string made of the characters `A`, `C`, `G` and `T`. Find the length of the longest block of consecutive equal characters.

**Input**

A single line with the string of `n` characters.

**Output**

The length of the longest repetition.

**Constraints:**

- 1 ≤ n ≤ 10^6
''',
    hints=['Scan once, keeping the length of the current run and the best one seen. Do not forget a run that ends at the last character.'],
    samples=[('ATTCGGGA\n', '3\n')],
    gen=rep_gen, solve=rep_solve,
)


# 4. Increasing Array --------------------------------------------------------

def inc_solve(inp):
    a = ints(inp)[1:]
    moves = 0
    cur = a[0]
    for x in a[1:]:
        if x < cur:
            moves += cur - x
        else:
            cur = x
    return f'{moves}\n'


def inc_gen(rng):
    tests = ['1\n1000000000\n', '3\n1 2 3\n', '3\n3 2 1\n']
    tests.append('10\n' + ' '.join(str(rng.randint(1, 10)) for _ in range(10)) + '\n')
    n = 20000
    tests.append(f'{n}\n' + ' '.join(str(rng.randint(1, 10**9)) for _ in range(n)) + '\n')
    n = 200000
    tests.append(f'{n}\n' + '1000000000 ' + ' '.join(['1'] * (n - 1)) + '\n')  # answer ~2e14
    n = 10000
    tests.append(f'{n}\n' + ' '.join(str(10**9 - i) for i in range(n)) + '\n')
    return tests


INCREASING = dict(
    slug='increasing-array', cses=1094, title='Increasing Array',
    statement='''
You are given an array of `n` integers. In one move you may increase any single element by 1. Find the minimum number of moves needed to make the array non-decreasing, i.e. every element is at least as large as the one before it.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

The minimum number of moves.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
''',
    hints=['Go left to right and raise each element to the running maximum. The total can reach about 2·10^14, so use 64-bit integers.'],
    samples=[('5\n3 2 5 1 7\n', '5\n')],
    gen=inc_gen, solve=inc_solve,
)


# 5. Permutations (checker) --------------------------------------------------

def perm_solve(inp):
    n = int(inp)
    if n == 1:
        return '1\n'
    if n <= 3:
        return 'NO SOLUTION\n'
    return ' '.join(map(str, list(range(2, n + 1, 2)) + list(range(1, n + 1, 2)))) + '\n'


def perm_gen(rng):
    return [f'{n}\n' for n in [1, 2, 3, 4, 5, 6, 7, 10, 1000, 50000]]


PERMUTATIONS = dict(
    slug='permutations', cses=1070, title='Permutations', checker=True,
    statement='''
A permutation of `1, 2, ..., n` is called *beautiful* if no two neighbouring elements differ by exactly 1.

Given `n`, construct any beautiful permutation, or report that none exists.

**Input**

A single integer `n`.

**Output**

A beautiful permutation of `1, 2, ..., n` on one line, separated by spaces. If there are several, print any of them. If none exists, print `NO SOLUTION`.

**Constraints:**

- 1 ≤ n ≤ 10^6
''',
    hints=['Try listing all even numbers first and then all odd numbers. Check the small cases n = 1, 2, 3 by hand.'],
    samples=[('5\n', '4 2 5 3 1\n'), ('3\n', 'NO SOLUTION\n')],
    gen=perm_gen, solve=perm_solve,
)


# 6. Number Spiral -----------------------------------------------------------

def spiral_value(y, x):
    z = max(y, x)
    if z % 2 == 0:
        return z * z - x + 1 if y == z else (z - 1) ** 2 + y
    return z * z - y + 1 if x == z else (z - 1) ** 2 + x


def spiral_solve(inp):
    a = ints(inp)
    t = a[0]
    return ''.join(f'{spiral_value(a[1 + 2 * i], a[2 + 2 * i])}\n' for i in range(t))


def spiral_gen(rng):
    small = [(y, x) for y in range(1, 6) for x in range(1, 6)]
    tests = ['25\n' + ''.join(f'{y} {x}\n' for y, x in small)]
    big = [(10**9, 10**9), (10**9, 1), (1, 10**9), (10**9 - 1, 10**9), (10**9, 10**9 - 1), (1, 1)]
    tests.append(f'{len(big)}\n' + ''.join(f'{y} {x}\n' for y, x in big))
    t = 5000
    qs = [(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(t)]
    tests.append(f'{t}\n' + ''.join(f'{y} {x}\n' for y, x in qs))
    # structured diagonal at larger t (compresses well)
    tests.append('15000\n' + ''.join(f'{i} {i}\n' for i in range(1, 15001)))
    return tests


SPIRAL = dict(
    slug='number-spiral', cses=1071, title='Number Spiral',
    statement='''
An infinite grid is filled with the positive integers in the following pattern (the top-left 5×5 corner is shown):

```
 1  2  9 10 25
 4  3  8 11 24
 5  6  7 12 23
16 15 14 13 22
17 18 19 20 21
```

The pattern continues forever: layer `k` consists of the cells whose larger coordinate is `k`, and the layers are filled one after another, alternating direction, exactly as in the picture.

Answer `t` queries: what number is in row `y`, column `x`?

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains two integers `y` and `x`.

**Output**

For each query, print the number at row `y`, column `x`.

**Constraints:**

- 1 ≤ t ≤ 10^5
- 1 ≤ y, x ≤ 10^9
''',
    hints=['The layer of a cell is z = max(y, x); the layer ends at z² and starts at (z−1)²+1. Whether z is even or odd tells you the direction. Answers reach 10^18.'],
    samples=[('3\n2 3\n1 1\n4 2\n', '8\n1\n15\n')],
    gen=spiral_gen, solve=spiral_solve,
)


# 7. Two Knights -------------------------------------------------------------

def knights_solve(inp):
    n = int(inp)
    out = []
    for k in range(1, n + 1):
        sq = k * k
        out.append(sq * (sq - 1) // 2 - 4 * (k - 1) * (k - 2))
    return '\n'.join(map(str, out)) + '\n'


def knights_gen(rng):
    return [f'{n}\n' for n in [1, 2, 3, 100, 9999, 10000]]


KNIGHTS = dict(
    slug='two-knights', cses=1072, title='Two Knights',
    statement='''
For every `k = 1, 2, ..., n`, count the ways to place two identical knights on a `k × k` chessboard so that they do not attack each other.

**Input**

A single integer `n`.

**Output**

`n` lines: the `k`-th line holds the answer for a `k × k` board.

**Constraints:**

- 1 ≤ n ≤ 10000
''',
    hints=['Count all pairs of squares, then subtract the attacking pairs. Each attacking pair fits inside a 2×3 or 3×2 rectangle, and each such rectangle contains exactly two of them.'],
    samples=[('8\n', '0\n6\n28\n96\n252\n550\n1056\n1848\n')],
    gen=knights_gen, solve=knights_solve,
)


# 8. Two Sets (checker) ------------------------------------------------------

def twosets_solve(inp):
    n = int(inp)
    total = n * (n + 1) // 2
    if total % 2:
        return 'NO\n'
    target = total // 2
    a, b = [], []
    for x in range(n, 0, -1):
        if x <= target:
            a.append(x)
            target -= x
        else:
            b.append(x)
    return f'YES\n{len(a)}\n{" ".join(map(str, a))}\n{len(b)}\n{" ".join(map(str, b))}\n'


def twosets_gen(rng):
    return [f'{n}\n' for n in [1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 100, 100000]]


TWOSETS = dict(
    slug='two-sets', cses=1092, title='Two Sets', checker=True,
    statement='''
Split the numbers `1, 2, ..., n` into two sets with equal sums, or report that it is impossible.

**Input**

A single integer `n`.

**Output**

If a split exists, print `YES` and then describe it:

- the size of the first set, then its elements on the next line;
- the size of the second set, then its elements on the next line.

Every number from 1 to `n` must appear in exactly one set. If there are several valid splits, print any of them. If no split exists, print `NO`.

**Constraints:**

- 1 ≤ n ≤ 10^6
''',
    hints=['A split exists exactly when n(n+1)/2 is even. Then walk from n down to 1 and greedily put each number into the first set while it still fits.'],
    samples=[('7\n', 'YES\n4\n1 2 4 7\n3\n3 5 6\n'), ('6\n', 'NO\n')],
    gen=twosets_gen, solve=twosets_solve,
)


PROBLEMS = [WEIRD, MISSING, REPETITIONS, INCREASING, PERMUTATIONS, SPIRAL, KNIGHTS, TWOSETS]
