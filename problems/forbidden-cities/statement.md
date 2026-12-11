There are `n` cities and `m` two-way roads, and every city can be reached from every other city. Answer `q` queries: given cities `a`, `b` and `c`, is there a route from `a` to `b` that never enters city `c`?

**Input**

- The first line contains `n`, `m` and `q`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`.
- Each of the next `q` lines contains three integers `a`, `b`, `c`: a query.

**Output**

For each query, print `YES` if such a route exists and `NO` otherwise.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ q ≤ 10^5
- 1 ≤ a, b, c ≤ n
- the road network is connected
