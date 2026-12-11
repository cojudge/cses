There are `n` line segments. Every segment starts at x-coordinate `0` and ends at x-coordinate `m`: segment `i` connects `(0, y1)` and `(m, y2)`. All endpoints have integer coordinates and every segment has an integer slope, i.e. `y2 − y1` is divisible by `m`.

For every `x = 0, 1, ..., m`, find the largest y-value that any segment reaches at that x.

**Input**

- The first line contains `n` and `m`.
- Each of the next `n` lines contains two integers `y1` and `y2`.

**Output**

`m + 1` integers: the maxima for `x = 0, 1, ..., m`.

**Constraints:**

- 1 ≤ n, m ≤ 10^5
- 0 ≤ y1, y2 ≤ 10^9
