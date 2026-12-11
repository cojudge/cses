DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` buildings in a row with heights `h[1], ..., h[n]`. Standing to the left of the row and looking right, you see a building if it is strictly taller than every building to its left.

Answer `q` queries: if only the buildings `a, a+1, ..., b` existed, how many of them would you see?

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `h[1], ..., h[n]`.
- Each of the next `q` lines contains two integers `a` and `b`.

**Output**

For each query, print the number of visible buildings.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ q ≤ 2·10^5
- 1 ≤ h[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
'''

HINTS = ['The visible buildings of [a, b] form a chain: a, then the next strictly taller building after a, and so on, as long as it is at most b.',
         'Jump along "next strictly taller" links with binary lifting, or process the queries by decreasing a with a monotonic stack.']

SAMPLES = [('5 3\n4 1 2 2 3\n1 5\n2 5\n3 4\n', '1\n3\n1\n')]


def fmt(x, lines):
    return f"{len(x)} {len(lines)}\n" + " ".join(map(str, x)) + "\n" + "\n".join(lines) + "\n"


def ranges(rng, n, q):
    out = []
    for _ in range(q):
        a = rng.randint(1, n)
        out.append(f"{a} {rng.randint(a, n)}")
    return out


def gen(rng):
    tests = ['1 1\n5\n1 1\n', fmt([3, 3, 3, 3], ranges(rng, 4, 6)), fmt([1, 2, 3, 4, 5], ranges(rng, 5, 10))]
    tests.append(fmt([rng.randint(1, 10) for _ in range(10)], ranges(rng, 10, 30)))
    tests.append(fmt([rng.randint(1, 1000) for _ in range(1000)], ranges(rng, 1000, 1000)))
    tests.append(fmt([rng.randint(1, 50) for _ in range(2000)], ranges(rng, 2000, 1500)))
    # increasing heights with noise: long chains
    n = 8000
    h = [i * 10000 + rng.randint(0, 15000) for i in range(n)]
    tests.append(fmt(h, ranges(rng, n, 8000)))
    tests.append(fmt(list(range(1, 131073)), ['1 131072'] * 200000))
    return tests
