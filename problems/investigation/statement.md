There are `n` cities and `m` one-way flights with prices. You plan to fly from city `1` to city `n` and want to know:

- the minimum price of a route,
- how many minimum-price routes there are, modulo `10^9+7`,
- the minimum number of flights in a minimum-price route,
- the maximum number of flights in a minimum-price route.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` with price `c`.

City `n` can be reached from city `1`.

**Output**

Print the four requested integers.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
