There are `n` cities and `m` one-way flights. Each flight goes from city `a` to city `b` and has a length `c`. Find the length of the shortest route from city `1` to every city.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a flight from `a` to `b` of length `c`.

Every city can be reached from city `1`.

**Output**

Print `n` integers: the shortest route lengths from city `1` to cities `1, 2, ..., n`.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
