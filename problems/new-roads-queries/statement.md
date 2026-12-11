There are `n` cities and initially no roads. On each of the next `m` days, one new road is built between two cities; roads are only added, never removed. After all roads are built, you are given `q` queries. For each query `(a, b)`, find the earliest day after which cities `a` and `b` are connected by a route (using roads built up to that day). Traveling from a city to itself takes `0` days. If they never become connected, the answer is `-1`.

**Input**

- The first line contains `n`, `m` and `q`.
- Each of the next `m` lines contains two integers `a` and `b`: the road built on that day (day 1, day 2, and so on).
- Each of the next `q` lines contains two integers `a` and `b`: a query.

**Output**

For each query, print the earliest connecting day, or `-1` if the cities never become connected.

**Constraints:**

- 1 ≤ n, m, q ≤ 2·10^5
- 1 ≤ a, b ≤ n
