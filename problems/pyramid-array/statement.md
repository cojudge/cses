Given an array of `n` distinct integers, in one move you may swap adjacent elements. Transform the array into a *pyramid*: first non-decreasing, then non-increasing (one of the two parts may be empty, so a purely increasing or decreasing array also counts). What is the minimum number of adjacent swaps needed?

**Input**

- The first line contains `n`.
- The second line contains `n` distinct integers `x[1], ..., x[n]`.

**Output**

Print the minimum number of adjacent swaps.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- all `x[i]` are distinct
