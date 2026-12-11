You are given two arrays of integers. Find a longest sequence that appears in both arrays as a subsequence, that is, whose elements occur in both arrays in the same order (not necessarily next to each other).

**Input**

- The first line contains `n` and `m`: the lengths of the two arrays.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `m` integers `b[1], ..., b[m]`.

**Output**

First print the length `k` of a longest common subsequence. Then print one such subsequence on the next line (`k` integers). If there are several answers, print any of them.

**Constraints:**

- 1 ≤ n, m ≤ 1000
- 1 ≤ a[i], b[i] ≤ 10^9
