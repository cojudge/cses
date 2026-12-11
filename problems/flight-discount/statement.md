There are `n` cities and `m` one-way flights, each with a price. You want the cheapest trip from city `1` to city `n`. You own one discount coupon that halves the price of a single flight on your trip: a flight of price `x` then costs `⌊x/2⌋`. The coupon can be used at most once.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` with price `c`.

City `n` can always be reached from city `1`.

**Output**

Print the minimum total price of a trip from city `1` to city `n`.

**Constraints:**

- 2 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
