You travel from city `1` to city `n` along directed flights with prices, always taking a minimum-price route. Determine which cities are visited by *every* minimum-price route from `1` to `n` (a route exists).

**Input**

- The first line contains `n` and `m`: the number of cities and flights.
- Each of the next `m` lines contains three integers `a b c`: a flight from `a` to `b` with price `c`.

**Output**

First print `k`, the number of cities that appear on every minimum-price route. Then print those `k` cities in increasing order, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
