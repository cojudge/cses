You are given a string of length `n` over uppercase letters `A`–`Z`, and `m` operations. In each operation, given positions `a` and `b` (1-indexed, in the current string), cut out the substring from `a` to `b` inclusive, close the gap, and append the cut-out piece at the end of the string. The length of the string never changes.

**Input**

- The first line contains `n` and `m`.
- The second line contains the string of length `n`.
- Each of the next `m` lines contains two integers `a` and `b` for one operation.

**Output**

Print the final string after all operations.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ a ≤ b ≤ n
