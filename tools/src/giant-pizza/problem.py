DIFFICULTY = 'Hard'
COMPARE = 'checker'

STATEMENT = '''
`n` family members order one pizza, and there are `m` possible toppings; the pizza may contain any subset of them. Every family member states two wishes, each of the form "topping `x` is good" (`+ x`) or "topping `x` is bad" (`- x`). A wish is fulfilled if a good topping is on the pizza or a bad topping is not.

Choose the toppings so that every family member has at least one of their two wishes fulfilled.

**Input**

- The first line contains `n` and `m`. The toppings are numbered `1, 2, ..., m`.
- Each of the next `n` lines contains two wishes, each written as `+ x` or `- x`.

**Output**

Print `m` symbols separated by spaces: for topping `i`, `+` if it is on the pizza and `-` otherwise. If there are several answers, print any of them.

If no choice satisfies everybody, print `IMPOSSIBLE`.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 1 ≤ x ≤ m
'''

HINTS = ['This is 2-SAT: the wish pair (p or q) becomes the implications ¬p → q and ¬q → p.',
         'It is unsatisfiable iff some topping and its negation share a strongly connected component; otherwise pick each value from the topological order of the components.']

SAMPLES = [('3 5\n+ 1 + 2\n- 1 + 3\n+ 4 - 2\n', '- + + + -\n')]


def fmt(m, wishes):
    return f'{len(wishes)} {m}\n' + ''.join(f'{s1} {x1} {s2} {x2}\n' for (s1, x1), (s2, x2) in wishes)


def satisfiable(rng, n, m):
    truth = [rng.random() < 0.5 for _ in range(m + 1)]
    wishes = []
    for _ in range(n):
        x1, x2 = rng.randint(1, m), rng.randint(1, m)
        s1, s2 = rng.choice('+-'), rng.choice('+-')
        good1 = (s1 == '+') == truth[x1]
        good2 = (s2 == '+') == truth[x2]
        if not good1 and not good2:
            s1 = '+' if truth[x1] else '-'
        wishes.append(((s1, x1), (s2, x2)))
    return fmt(m, wishes)


def rand(rng, n, m):
    return fmt(m, [((rng.choice('+-'), rng.randint(1, m)), (rng.choice('+-'), rng.randint(1, m))) for _ in range(n)])


def gen(rng):
    tests = ['1 1\n+ 1 + 1\n', '2 1\n+ 1 + 1\n- 1 - 1\n', '1 3\n- 2 + 2\n',
             '4 2\n+ 1 + 2\n+ 1 - 2\n- 1 + 2\n- 1 - 2\n']
    tests += [satisfiable(rng, 10, 6), rand(rng, 30, 10), rand(rng, 1500, 1000), satisfiable(rng, 2000, 1500)]
    tests.append(satisfiable(rng, 10000, 8000))
    # long implication chain forcing a contradiction
    m = 5000
    w = [(('+', i), ('-', i + 1)) for i in range(1, m)]   # x[i+1] -> x[i]
    w += [(('+', m), ('+', m)), (('-', 1), ('-', 1))]       # x[m] true, x[1] false
    rng.shuffle(w)
    tests.append(fmt(m, w))
    return tests
