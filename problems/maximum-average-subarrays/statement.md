You are given an array `x1, ..., xn` of positive integers. For each index `i`, consider all subarrays ending at `i` (starting anywhere from `1` to `i`). Among them choose one with maximum average; if several have the same maximum average, choose the longest. Print, for each `i`, the length of the chosen subarray.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x1, ..., xn`.

**Output**

Print `n` integers: the lengths of the chosen subarrays for `i = 1, ..., n`, separated by spaces.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ xi ≤ 10^6
