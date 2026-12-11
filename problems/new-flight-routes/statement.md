There are `n` cities and `m` existing one-way flights between them. You may add new one-way flights between any pairs of distinct cities. Add the minimum possible number of new flights so that the resulting network is strongly connected: from every city you can reach every other city following flight directions.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains two integers `a` and `b`: an existing flight from city `a` to city `b`.

**Output**

First print `k`, the minimum number of new flights. Then print `k` lines, each with two integers `a b` describing a new flight from `a` to `b`. Any valid minimum solution may be printed.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ m ≤ 2·10^5
- 1 ≤ a, b ≤ n
