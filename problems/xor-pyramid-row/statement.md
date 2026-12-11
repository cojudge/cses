A xor pyramid is built from a bottom row of `n` numbers. Every row above it is one number shorter, and each number in it equals the xor of the two numbers directly below it (its lower-left and lower-right neighbours). The top row contains a single number.

Given the bottom row, print all numbers of the `k`-th row counted from the top (the top row is row 1, so row `k` contains `k` numbers).

**Input**

- The first line contains `n` and `k`.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`: the bottom row.

**Output**

The `k` numbers of the `k`-th row from the top, from left to right.

**Constraints:**

- 1 ≤ k ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ 10^9
