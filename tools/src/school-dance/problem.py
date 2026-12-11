DIFFICULTY = 'Medium'
COMPARE = 'checker'

STATEMENT = '''
A school has `n` boys and `m` girls, and there are `k` possible dance pairs, each made of one boy and one girl who are willing to dance together. Every pupil can be in at most one pair.

Find the maximum number of pairs that can dance at the same time, and show the pairs.

**Input**

- The first line contains `n`, `m` and `k`. The boys are numbered `1, ..., n` and the girls `1, ..., m`.
- Each of the next `k` lines contains two integers `a` and `b`: boy `a` and girl `b` are willing to dance together.

**Output**

First print `r`, the maximum number of pairs. Then print `r` lines, each with a boy and a girl forming a pair. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 500
- 1 ≤ k ≤ 1000
- 1 ≤ a ≤ n
- 1 ≤ b ≤ m
'''

HINTS = ['This is maximum bipartite matching.',
         'For every boy, search for an augmenting path: a free girl, or a matched girl whose partner can be moved to another girl.']

SAMPLES = [('3 2 4\n1 1\n1 2\n2 1\n3 1\n', '2\n1 2\n3 1\n')]


def fmt(n, m, pairs):
    return f'{n} {m} {len(pairs)}\n' + ''.join(f'{a} {b}\n' for a, b in pairs)


def rand(rng, n, m, k):
    have = set()
    while len(have) < k:
        have.add((rng.randint(1, n), rng.randint(1, m)))
    pairs = list(have)
    rng.shuffle(pairs)
    return fmt(n, m, pairs)


def gen(rng):
    tests = ['1 1 1\n1 1\n', '2 2 3\n1 1\n1 2\n2 1\n', '3 1 3\n1 1\n2 1\n3 1\n']
    tests += [rand(rng, 10, 8, 20), rand(rng, 100, 120, 300), rand(rng, 500, 500, 1000), rand(rng, 500, 30, 1000)]
    # chain where greedy first-choice matching is far from optimal
    n = 500
    pairs = []
    for i in range(1, n + 1):
        pairs.append((i, i))
        if i < n:
            pairs.append((i + 1, i))
    pairs.sort(key=lambda p: (p[0], -p[1]))  # each boy lists the girl that blocks the next boy first
    tests.append(fmt(n, n, pairs))
    tests.append(rand(rng, 40, 40, 1000))
    return tests
