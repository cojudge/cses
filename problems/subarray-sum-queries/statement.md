You are given an array of `n` integers and `m` updates. Each update changes one value. After every update, print the maximum sum of a contiguous subarray of the whole array. The empty subarray (sum 0) is allowed, so the answer is never negative.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Each of the next `m` lines contains two integers `k` and `x`: the value at position `k` becomes `x`.

**Output**

After each update, print the maximum subarray sum.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- -10^9 ≤ x[i], x ≤ 10^9
- 1 ≤ k ≤ n
