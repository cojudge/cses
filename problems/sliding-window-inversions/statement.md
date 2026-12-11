You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, count its inversions: pairs of positions `i < j` inside the window with `x[i] > x[j]`.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the number of inversions in each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
