You maintain a list of arrays, all of length `n`. Initially the list contains a single array. Process `q` queries of three kinds:

- `1 k a x`: in array `k`, set the value at position `a` to `x`;
- `2 k a b`: print the sum of positions `a..b` of array `k`;
- `3 k`: append a copy of array `k` to the end of the list (it gets the next free number).

Arrays are numbered `1, 2, 3, ...` in the order they were added. A copy is independent: later changes to either array do not affect the other.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `t[1], ..., t[n]`: the initial array.
- Each of the next `q` lines contains a query in one of the formats above. Every query refers to an existing array.

**Output**

For each query of the second kind, print the sum.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ t[i], x ≤ 10^9
- 1 ≤ a ≤ b ≤ n
