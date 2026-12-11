A xor pyramid is built from a bottom row of `n` numbers. Every row above it is one number shorter, and each number in it equals the xor of the two numbers directly below it (its lower-left and lower-right neighbours). The top row contains a single number.

Given the bottom row, find the leftmost number of every row.

**Input**

- The first line contains `n`, the length of the bottom row.
- The second line contains `n` integers `a[1], a[2], ..., a[n]`.

**Output**

`n` integers: the leftmost number of each row, starting with the bottom row and ending with the top.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ a[i] ≤ 10^9
