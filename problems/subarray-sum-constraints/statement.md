Construct an array `x1, ..., xn` of integers satisfying `m` constraints of the form: the sum `xl + ... + xr` equals `s`. If no such array exists (within the required bound `|xi| <= 10^15`), print `NO`.

**Input**

- The first line contains `n` and `m`.
- Each of the next `m` lines contains three integers `l r s`: the sum of `x[l..r]` must equal `s`.

**Output**

If a solution exists, print `YES` on the first line and the array `x1, ..., xn` on the second line. Any valid solution may be printed. Otherwise print only `NO`.

**Constraints:**

- 1 ≤ n ≤ 5000
- 0 ≤ m ≤ 2·10^5
- 1 ≤ l ≤ r ≤ n
- -10^9 ≤ s ≤ 10^9
