An infinite grid is filled with the positive integers in the following pattern (the top-left 5×5 corner is shown):

```
 1  2  9 10 25
 4  3  8 11 24
 5  6  7 12 23
16 15 14 13 22
17 18 19 20 21
```

The pattern continues forever: layer `k` consists of the cells whose larger coordinate is `k`, and the layers are filled one after another, alternating direction, exactly as in the picture.

Answer `t` queries: what number is in row `y`, column `x`?

**Input**

- The first line contains `t`.
- Each of the next `t` lines contains two integers `y` and `x`.

**Output**

For each query, print the number at row `y`, column `x`.

**Constraints:**

- 1 ≤ t ≤ 10^5
- 1 ≤ y, x ≤ 10^9
