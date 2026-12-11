There are `n` cities connected by `n - 1` roads forming a tree. The distance between two cities is the number of roads on their unique route. A company wants to open offices in some cities, subject to every pair of offices being at distance at least `d`. Find the maximum possible number of offices and one set of cities attaining it.

**Input**

- The first line contains `n` and `d`.
- Each of the next `n - 1` lines contains two integers `a b`: a road between cities `a` and `b`.

**Output**

First print `k`, the maximum number of offices. Then print `k` cities that will have offices, separated by spaces. Any valid optimal set may be printed.

**Constraints:**

- 1 ≤ n, d ≤ 2·10^5
- 1 ≤ a, b ≤ n
