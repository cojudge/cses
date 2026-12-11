You are given a cyclic array of `n` values (positions `n` and `1` are neighbours). Divide the cycle into contiguous subarrays (arcs) covering every element exactly once, so that the sum of each subarray is at most `k`. Every individual value is at most `k`, so a division always exists. What is the minimum possible number of subarrays?

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

Print the minimum number of subarrays.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ k ≤ 10^18
