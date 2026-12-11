`n` children sit around a round table. Child `i` currently has `a[i]` units of food and wants `b[i]` units; the total food is the same before and after. In one step a child may give one unit of food to a neighbour (left or right on the cycle). What is the minimum total number of steps needed so that everyone ends with their desired amount?

**Input**

- The first line contains `n`.
- The second line contains `n` integers `a[1], ..., a[n]`.
- The third line contains `n` integers `b[1], ..., b[n]` (with the same total sum as the `a` values).

**Output**

Print the minimum number of steps.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ a[i], b[i] ≤ 10^6
- the sums of `a` and `b` are equal
