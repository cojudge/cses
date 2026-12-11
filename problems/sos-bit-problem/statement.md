You are given a list of `n` integers. For each element `x` of the list, compute three counts over all elements `y` of the list (`y` ranges over all `n` elements, including `x` itself and repeated values):

1. the number of `y` with `x | y = x` (bitwise or),
2. the number of `y` with `x & y = x` (bitwise and),
3. the number of `y` with `x & y ≠ 0`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], x[2], ..., x[n]`.

**Output**

`n` lines, one per element in input order, each containing the three counts.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^6
