Given an array of `n` integers, find for every position the nearest position to its left that holds a strictly smaller value. If there is none, the answer for that position is `0`.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x[1], ..., x[n]`.

**Output**

`n` integers: for each position `i`, the (1-indexed) position of the closest element to the left that is smaller than `x[i]`, or `0` if no such element exists.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
