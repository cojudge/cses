You are given an array that contains each integer from `1` to `n` exactly once. The numbers are collected in the order `1, 2, ..., n`: in one round you walk through the array from left to right and pick up the next needed number whenever you meet it.

You will perform `m` operations. Each operation swaps the elements at positions `a` and `b`. After each operation, print how many rounds are needed to collect all the numbers in the current array.

**Input**

- The first line contains `n` and `m`.
- The second line contains `n` integers: the initial array, a permutation of `1..n`.
- Each of the next `m` lines contains `a` and `b`: the positions to swap.

**Output**

`m` integers, one per line: the number of rounds after each swap.

**Constraints:**

- 1 ≤ n, m ≤ 2·10^5
- 1 ≤ a, b ≤ n
