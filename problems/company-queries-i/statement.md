A company has `n` employees, numbered `1, 2, ..., n`, forming a hierarchy: employee `1` is the general director, and every other employee has exactly one direct boss. Following boss links from any employee leads up to the general director.

Answer `q` questions. Each question names an employee `x` and a number `k`, and asks who is the boss of `x` exactly `k` levels higher up — the direct boss is 1 level higher, that boss's boss is 2 levels higher, and so on. If climbing `k` levels would go above the general director, there is no such boss.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n - 1` integers `e[2], ..., e[n]`: for each employee `2, 3, ..., n`, their direct boss.
- Then there are `q` lines, each with two integers `x` and `k`.

**Output**

For each question, print the employee number of the boss `k` levels above `x`, or `-1` if no such boss exists. Each answer on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ e[i] ≤ i - 1
- 1 ≤ x ≤ n
- 1 ≤ k ≤ n
