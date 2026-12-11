A building plan is drawn on an `n × m` grid. Every cell is either floor (`.`) or wall (`#`). From a floor cell you can step to the floor cell directly above, below, left or right of it.

A room is a maximal group of floor cells that can all reach each other. Count the rooms.

**Input**

- The first line contains `n` and `m`: the number of rows and columns.
- Then `n` lines follow, each with `m` characters `.` or `#`.

**Output**

The number of rooms.

**Constraints:**

- 1 ≤ n, m ≤ 1000
