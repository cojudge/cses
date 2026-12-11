`n` children numbered `1` to `n` stand in a circle in this order. Starting just after the last removed child (initially at child `1`), repeatedly skip `k` children and remove the next one, going around the circle (it closes up as children leave) until nobody is left. For `k = 0` the children are removed in the order `1, 2, ..., n`.

Print the numbers of the children in the order in which they are removed.

**Input**

A single line with `n` and `k`.

**Output**

`n` integers: the removal order.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ k ≤ 10^9
