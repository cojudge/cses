You are given an array of `n` integers. In one operation, choose two numbers `a` and `b` currently in the array, remove both, and insert `|a - b|`. Perform exactly `n - 1` operations until one number remains. Find a sequence of operations leaving `0`, or determine that it is impossible.

**Input**

- The first line contains `n`.
- The second line contains `n` integers `x1, ..., xn`.

**Output**

If a solution exists, print `n - 1` lines, each with two integers `a b`: the numbers chosen in that operation (they must both be present in the current array). If there are several solutions, print any of them. If no solution exists, print only `-1`.

**Constraints:**

- 2 ≤ n ≤ 1000
- 1 ≤ xi ≤ 1000
