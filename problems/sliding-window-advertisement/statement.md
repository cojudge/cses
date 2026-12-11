A fence consists of `n` vertical boards of width 1 with heights `x[1], ..., x[n]`. An advertisement is an axis-parallel rectangle placed on the fence: it covers a contiguous range of boards and its height cannot exceed the lowest of them.

For every window of `k` consecutive boards, from left to right, find the maximum area of an advertisement that fits entirely within that window.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the maximum area for each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
