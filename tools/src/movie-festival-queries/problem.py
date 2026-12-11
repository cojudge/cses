DIFFICULTY = 'Hard'
COMPARE = 'tokens'

STATEMENT = '''
A festival shows `n` movies, each with a start time and an end time. You may watch two movies one after the other if the first ends no later than the second starts.

Answer `q` queries: if you arrive at time `a` and must leave at time `b`, what is the maximum number of movies you can watch completely? A movie may start exactly when you arrive, and the last one may end exactly when you leave.

**Input**

- The first line contains `n` and `q`.
- Each of the next `n` lines contains two integers: the start and end time of a movie.
- Each of the next `q` lines contains two integers `a` and `b`: your arrival and leaving time.

**Output**

For each query, print the maximum number of movies.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ start < end ≤ 10^6 for every movie
- 1 ≤ a < b ≤ 10^6 for every query
'''

HINTS = ['For a single query the greedy "always take the movie that ends first among those starting no earlier than now" is optimal.',
         'Precompute where one greedy step leads from every time point and use binary lifting to take many steps at once.']

SAMPLES = [('4 3\n2 5\n6 10\n4 7\n9 10\n5 9\n2 10\n7 10\n', '0\n2\n1\n')]


def case(rng, n, q, tmax, maxlen):
    lines = []
    for _ in range(n):
        s = rng.randint(1, tmax - 1)
        lines.append(f'{s} {rng.randint(s + 1, min(tmax, s + maxlen))}')
    lines.sort(key=lambda l: int(l.split()[0]))  # sorted lines compress better; order is irrelevant
    queries = []
    for _ in range(q):
        a = rng.randint(1, tmax - 1)
        queries.append((a, rng.randint(a + 1, tmax)))
    lines += [f'{a} {b}' for a, b in sorted(queries)]
    return f'{n} {q}\n' + '\n'.join(lines) + '\n'


def gen(rng):
    return ['1 3\n1 1000000\n1 1000000\n1 999999\n2 1000000\n',
            '3 3\n1 2\n2 3\n3 4\n1 4\n1 3\n2 4\n',
            case(rng, 10, 30, 20, 5), case(rng, 1000, 1000, 2000, 50), case(rng, 2000, 1500, 1000, 100),
            case(rng, 2000, 2000, 1000, 30),
            case(rng, 6000, 6000, 1000, 20),
            '200000 200000\n' + ' '.join(f'{i} {i+1}' for i in range(1, 200001)) + '\n' + ('1 200000\n' * 200000)]
