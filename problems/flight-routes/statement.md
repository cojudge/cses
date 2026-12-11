There are `n` cities and `m` one-way flights with prices. Find the prices of the `k` cheapest routes from city `1` to city `n`. A route may visit cities (including `1` and `n`) several times, and different routes with the same price are counted separately.

**Input**

- The first line contains `n`, `m` and `k`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` with price `c`.

There are at least `k` different routes from city `1` to city `n`.

**Output**

Print `k` integers: the prices of the `k` cheapest routes in non-decreasing order.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
- 1 ≤ k ≤ 10
