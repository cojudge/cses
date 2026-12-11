There are `n` cities and `m` one-way flights between them. City `1` is the start and city `n` is the destination; a route from `1` to `n` exists. A city is *critical* if it appears on every route (directed path) from city `1` to city `n`.

Find all critical cities.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

**Output**

First print `k`, the number of critical cities. Then print the `k` critical cities in increasing order, separated by spaces.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
