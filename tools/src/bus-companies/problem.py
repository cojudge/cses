DIFFICULTY = 'Medium'
COMPARE = 'tokens'

STATEMENT = '''
There are `n` cities and `m` bus companies. Company `i` operates in a set of cities and sells tickets for a price `c[i]`: buying one ticket lets you travel between any two cities the company operates in, and each such trip costs the ticket price again.

Given that travel is possible from city `1` to every city, find the cheapest route cost from city `1` to each city.

**Input**

- The first line contains `n` and `m`: the number of cities and bus companies. City `1` is the start.
- The second line contains `m` integers `c1, ..., cm`: the ticket costs.
- Then, for each company, a line with `k` (the number of cities it operates in) followed by a line with its `k` cities.

**Output**

Print `n` integers: the cheapest route costs from city `1` to cities `1, 2, ..., n`, separated by spaces.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 1 ≤ c ≤ 10^9
- 2 ≤ k ≤ n for each company
- 1 ≤ a ≤ n for each listed city
- The sum of all `k` over companies is at most 2·10^5
'''

HINTS = ['Model the companies as extra nodes in a bipartite graph: city -> company edges cost the ticket price, company -> city edges cost 0.',
         'Dijkstra from city 1 in that graph (total size linear in the sum of company sizes) gives all cheapest costs.']

SAMPLES = [('5 3\n4 3 2\n3\n1 4 3\n2\n5 1\n4\n2 3 4 5\n', '0 5 4 4 3\n')]


def gen(rng):
    def fmt(n, costs, companies):
        out = [f'{n} {len(companies)}', ' '.join(map(str, costs))]
        for cities in companies:
            out.append(str(len(cities)))
            out.append(' '.join(map(str, cities)))
        return '\n'.join(out) + '\n'

    def random_companies(n, extra, max_size):
        companies = [[i, i + 1] for i in range(1, n)]
        costs = [rng.randint(1, 1000) for _ in companies]
        for _ in range(extra):
            size = rng.randint(2, max_size)
            companies.append(rng.sample(range(1, n + 1), size))
            costs.append(rng.randint(1, 1000))
        return costs, companies

    max_costs, max_companies = random_companies(16000, 0, 2)
    max_costs.append(1000)
    max_companies.append(list(range(1, 16001)))

    return [
        fmt(2, [7], [[1, 2]]),
        fmt(1000, [5], [list(range(1, 1001))]),
        fmt(5, [100, 1], [[1, 2, 3], [3, 4, 5]]),
        fmt(1000, *random_companies(1000, 500, 10)),
        fmt(16000, max_costs, max_companies),
    ]
