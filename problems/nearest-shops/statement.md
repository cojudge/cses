There are `n` cities connected by `m` two-way roads, and `k` of the cities have a shop. For every city, find the distance (number of roads) to the nearest shop located in a **different** city.

**Input**

- The first line contains `n`, `m` and `k`. The cities are numbered `1, 2, ..., n`.
- The second line contains `k` distinct integers: the cities that have a shop.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`.

**Output**

Print `n` integers: for each city, the distance to the nearest shop in another city, or `-1` if there is none.

**Constraints:**

- 1 ≤ k ≤ n ≤ 10^5
- 0 ≤ m ≤ 2·10^5
