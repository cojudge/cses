A country has `n` cities joined by `m` two-way roads. You want to add new roads so that every city can be reached from every other city.

Find the minimum number of new roads and list one possible set of them.

**Input**

- The first line contains `n` and `m`. The cities are numbered `1, 2, ..., n`.
- Each of the next `m` lines contains two integers `a` and `b`: a road between cities `a` and `b`.

No road connects a city to itself, and there is at most one road between any pair of cities.

**Output**

First print `k`, the minimum number of roads to build. Then print `k` lines, each with two cities `a` and `b` that a new road joins. If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
