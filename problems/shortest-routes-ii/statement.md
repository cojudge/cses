There are `n` cities and `m` two-way roads, each with a length. Answer `q` queries: what is the length of the shortest route between cities `a` and `b`?

**Input**

- The first line contains `n`, `m` and `q`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a road of length `c` between `a` and `b`.
- Each of the next `q` lines contains two integers `a` and `b`: a query.

There may be several roads between the same pair of cities.

**Output**

For each query print the length of the shortest route, or `-1` if there is no route.

**Constraints:**

- 1 ≤ n ≤ 500
- 1 ≤ m ≤ n^2
- 1 ≤ q ≤ 10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
