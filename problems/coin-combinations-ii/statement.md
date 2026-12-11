You have `n` coin types with distinct positive integer values and an unlimited supply of each. Count the ways to form the sum `x` when the **order does not matter**: two ways are the same if they use each coin type the same number of times. For sum 9 with coins 2, 3 and 5 there are three ways: 2+2+5, 3+3+3 and 2+2+2+3.

Print the count modulo 10^9+7.

**Input**

- The first line contains `n` and `x`.
- The second line contains `n` distinct integers `c[1], ..., c[n]`: the coin values.

**Output**

The number of distinct coin multisets with sum `x`, modulo 10^9+7.

**Constraints:**

- 1 ≤ n ≤ 100
- 1 ≤ x ≤ 10^6
- 1 ≤ c[i] ≤ 10^6
