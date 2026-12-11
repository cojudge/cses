There are `n` line segments with integer endpoints and integer slopes. Segment `i` connects `(x1, y1)` and `(x2, y2)` with `x1 < x2`, and `y2 − y1` is divisible by `x2 − x1`. A segment covers every x with `x1 ≤ x ≤ x2`.

For every `x = 0, 1, ..., m`, find the largest y-value of a segment at that x, or `−1` if no segment covers x.

**Input**

- The first line contains `n` and `m`.
- Each of the next `n` lines contains four integers `x1`, `y1`, `x2`, `y2`.

**Output**

`m + 1` integers: the answers for `x = 0, 1, ..., m`.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 0 ≤ x1 < x2 ≤ m
- 0 ≤ y1, y2 ≤ 10^9
