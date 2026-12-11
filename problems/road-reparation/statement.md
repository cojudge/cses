There are `n` cities and `m` two-way roads, but every road is broken. Repairing a road has a known cost. Choose roads to repair so that every city can reach every other city through repaired roads, with the smallest possible total cost.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains three integers `a`, `b`, `c`: a road between `a` and `b` whose repair costs `c`.

No road joins a city to itself, and there is at most one road between any two cities.

**Output**

Print the minimum total repair cost, or `IMPOSSIBLE` if the cities cannot all be connected.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
- 1 ≤ c ≤ 10^9
