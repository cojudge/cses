An array contains every number from `1` to `n` exactly once. You collect the numbers in increasing order. In one round you scan the array from left to right and pick up as many numbers as you can in order, starting from the smallest number not collected yet: whenever you meet the number you need next, you take it and move on to the following one.

For every `k = 1, 2, ..., n`, count the arrays (permutations of `1..n`) that need exactly `k` rounds.

**Input**

A single line with the integer `n`.

**Output**

`n` lines: for each `k = 1, 2, ..., n`, the number of arrays needing exactly `k` rounds, modulo `10^9 + 7`.

**Constraints:**

- 1 ≤ n ≤ 5000
