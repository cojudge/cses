`n` children numbered `1, 2, ..., n` stand in a circle. Going around the circle, every second child is removed (child 2 first, then 4, and so on, continuing around the circle with the remaining children) until nobody is left.

Answer `q` queries: with `n` children, which child is the `k`-th one to be removed?

**Input**

- The first line contains `q`.
- Each of the next `q` lines contains two integers `n` and `k`.

**Output**

For each query, print the number of the `k`-th removed child.

**Constraints:**

- 1 ≤ q ≤ 10^5
- 1 ≤ k ≤ n ≤ 10^9
