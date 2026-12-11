An `n × n` grid has some squares that contain traps. You start in the upper-left square and want to reach the lower-right square, moving only **right** or **down** one square at a time and never stepping on a trap. Count the possible paths modulo 10^9+7.

**Input**

- The first line contains `n`.
- The next `n` lines each contain `n` characters: `.` for a free square and `*` for a trap.

**Output**

The number of paths modulo 10^9+7. If a trap is on the start or the end square, the answer is 0.

**Constraints:**

- 1 ≤ n ≤ 1000
