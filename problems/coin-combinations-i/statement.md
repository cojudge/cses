You have `n` coin types with distinct positive integer values and an unlimited supply of each. Count the ways to form the sum `x`, where the **order** of the coins matters: for sum 9 with coins 2 and 5, the sequences 2+2+5, 2+5+2 and 5+2+2 are three different ways.

Print the count modulo 10^9+7.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` distinct integers `c[1], ..., c[n]`: the coin values.

**Output**

The number of ordered ways to form the sum `x`, modulo 10^9+7.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x ≤ 10^6
- 1 ≤ c[i] ≤ 10^6
