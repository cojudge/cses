A company has `n` employees, numbered `1, 2, ..., n`, forming a hierarchy: employee `1` is the general director, and every other employee has exactly one direct boss. Following boss links from any employee leads up to the general director.

An employee `c` is a common boss of `a` and `b` if `c` is `a` or a boss above `a`, and likewise for `b`. Answer `q` questions asking for the lowest (deepest) common boss of two employees.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n - 1` integers `e[2], ..., e[n]`: for each employee `2, 3, ..., n`, their direct boss.
- Then there are `q` lines, each with two integers `a` and `b`.

**Output**

For each question, print the lowest common boss of `a` and `b`. Each answer on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ e[i] ≤ i - 1
- 1 ≤ a, b ≤ n
