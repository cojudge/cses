There are `n` cities and `m` one-way flights. You want to travel from city `1` to city `n` and visit every city exactly once along the way. How many such routes are there?

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a flight from city `a` to city `b`.

**Output**

Print the number of routes modulo `10^9+7`.

**Constraints:**

- 2 ≤ n ≤ 20
- 1 ≤ m ≤ n^2
- 1 ≤ a, b ≤ n
