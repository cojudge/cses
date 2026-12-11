A street runs from position `0` to position `x`. Initially there are no traffic lights. Then `n` traffic lights are added one after another; the `i`-th is placed at position `p[i]` (all positions are distinct).

After each addition, print the length of the longest stretch of street (between two neighbouring lights, or a light and an end of the street) that contains no traffic light.

**Input**

- The first line contains `x` and `n`.
- The second line contains `n` distinct integers `p[1], ..., p[n]`.

**Output**

`n` integers on one line: the longest light-free stretch after each addition.

**Constraints:**

- 1 ≤ x ≤ 10^9
- 1 ≤ n ≤ min(x - 1, 2·10^5)
- 0 < p[i] < x
