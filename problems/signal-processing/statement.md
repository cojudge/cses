You are given a signal `a` of length `n` and a mask `b` of length `m`. Move the mask through the signal from left to right, starting with only its last element overlapping the first signal element, then the last two, and so on, until it is fully overlapping, and continuing until only its first element overlaps the last signal element. At each mask position, compute the sum of products of aligned signal and mask values over the overlapping part.

**Input**

- The first line contains `n` and `m`: the lengths of the signal and the mask.
- The second line contains `n` integers `a1, ..., an`.
- The third line contains `m` integers `b1, ..., bm`.

**Output**

Print `n + m - 1` integers: the overlap sums at each mask position from left to right, separated by spaces.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ ai, bi ≤ 100
