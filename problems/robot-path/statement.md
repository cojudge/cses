A robot starts at the point `(0, 0)` and receives `n` commands. Each command moves it a given distance up, down, left or right.

The robot stops after the last command, or immediately when it reaches a point it has visited before (the starting point counts as visited). Compute the total distance the robot travels.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains a character `d` and an integer `x`: move distance `x` in direction `d`, where `d` is `U` (up), `D` (down), `L` (left) or `R` (right).

**Output**

The total distance travelled.

**Constraints:**

- 1 ≤ n ≤ 10^5
- 1 ≤ x ≤ 10^6
