A company has `n` employees, numbered `1, 2, ..., n`, and employee `1` is the general director. Every other employee has exactly one direct boss, and following boss links always leads up to the general director, so the hierarchy forms a rooted tree.

For each employee, count all employees below them in the hierarchy — both direct subordinates and subordinates of subordinates. An employee with nobody below them has a count of `0`.

**Input**

- The first line contains `n`.
- The second line contains `n - 1` integers: for each employee `2, 3, ..., n`, their direct boss.

**Output**

`n` integers, separated by spaces: for each employee `1, 2, ..., n` in order, the number of their subordinates.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
