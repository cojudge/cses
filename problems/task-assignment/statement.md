A company has `n` employees and `n` tasks. The cost of assigning task `j` to employee `i` is given. Every employee must be assigned to exactly one task, and every task gets exactly one employee. Find a minimum-total-cost assignment and print it.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `n` integers: the costs for that employee to do each task.

**Output**

First print the minimum total cost. Then print `n` lines, each with two integers `a b` meaning employee `a` is assigned task `b`. If there are several optimal assignments, print any of them.

**Constraints:**

- 1 ≤ n ≤ 200
- 1 ≤ cij ≤ 1000
