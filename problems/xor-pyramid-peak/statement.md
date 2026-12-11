A xor pyramid is built from a bottom row of `n` numbers. Every row above it is one number shorter, and each number in it equals the xor of the two numbers directly below it (its lower-left and lower-right neighbours). The top row contains a single number.

Given the bottom row, find the number at the top of the pyramid.

**Input**

- The first line contains `n`, the length of the bottom row.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`.

**Output**

The number at the top of the pyramid.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ 10^9
