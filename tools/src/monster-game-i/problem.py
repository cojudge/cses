DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
You are playing a game with `n` levels, and every level has a monster with a given strength. On levels `1` to `n - 1` you may either kill the monster or escape from it; on level `n` you must kill the final monster to win.

Killing a monster of strength `s` takes time `s * f`, where `f` is your current skill factor (smaller is better). Killing monster `i` replaces your skill factor with `f[i]` for the remaining levels; escaping leaves your skill factor unchanged.

The strengths are given in nondecreasing order and the skill factors in nonincreasing order. Find the minimum total time to win.

**Input**

- The first line contains `n` and `x`, your initial skill factor.
- The second line contains `n` integers `s1, ..., sn`: the monster strengths.
- The third line contains `n` integers `f1, ..., fn`: your skill factor after killing each monster.

**Output**

Print the minimum total time.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x ≤ 10^6
- 1 ≤ s1 ≤ s2 ≤ ... ≤ sn ≤ 10^6
- x ≥ f1 ≥ f2 ≥ ... ≥ fn ≥ 1
'''

HINTS = ['Let best[i] be the minimum cost of a play whose last killed monster is i; the transition considers the previously killed monster (or none).',
         'best[i] is a minimum of lines slope f[j], intercept best[j], evaluated at x = s[i]; slopes arrive nonincreasing and queries are nondecreasing, so a monotone convex hull trick works.']

SAMPLES = [('5 100\n20 30 30 50 90\n90 60 20 20 10\n', '4800\n')]


def gen(rng):
    def fmt(x, strengths, factors):
        return (f'{len(strengths)} {x}\n'
                + ' '.join(map(str, strengths)) + '\n'
                + ' '.join(map(str, factors)) + '\n')

    def random_case(n, hi):
        x = rng.randint(1, hi)
        strengths = sorted(rng.randint(1, hi) for _ in range(n))
        factors = sorted((rng.randint(1, x) for _ in range(n)), reverse=True)
        return fmt(x, strengths, factors)

    return [
        fmt(5, [7], [3]),
        fmt(100, [10, 20, 30], [100, 100, 100]),
        fmt(100, [10, 10, 10, 10], [1, 1, 1, 1]),
        fmt(1000, [5, 6, 7, 1000], [900, 800, 1, 1]),
        random_case(100, 1000),
        random_case(1000, 1000000),
        random_case(200000, 1000),
    ]
