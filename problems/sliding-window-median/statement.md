You are given an array of `n` integers and a window size `k`. For every window of `k` consecutive elements, from left to right, find its median: the middle element after sorting. When `k` is even there are two middle elements, and the median is the smaller of them.

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print `n − k + 1` integers: the median of each window.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
