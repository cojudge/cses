You are given an `n × n` grid filled with uppercase letters. Starting in the upper-left square, you walk to the lower-right square moving only **right** or **down**, and write down the letter of every square you visit (including the first and last). Each path produces a string of length `2n - 1`.

Find the lexicographically smallest string that a path can produce.

**Input**

- The first line contains `n`.
- The next `n` lines each contain `n` uppercase letters `A`-`Z`: the grid.

**Output**

The lexicographically smallest path string.

**Constraints:**

- 1 ≤ n ≤ 3000
