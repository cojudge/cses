You are given a string of length `n` over the lowercase letters `a`–`z`, with positions numbered `1, 2, ..., n`. Process `m` operations:

- `1 k x`: change the character at position `k` to `x`.
- `2 a b`: determine whether the substring from position `a` to position `b` (both included) is a palindrome, that is, it reads the same forwards and backwards.

**Input**

- The first line contains `n` and `m`.
- The second line contains the string.
- Then there are `m` lines describing the operations, each either `1 k x` or `2 a b`.

**Output**

For each operation of the second kind, print `YES` if the substring is a palindrome, otherwise print `NO`.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ k ≤ n
- 1 ≤ a ≤ b ≤ n
