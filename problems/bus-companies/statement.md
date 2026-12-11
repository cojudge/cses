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
