A company wants to hire exactly `a` programmers and `b` artists from `n` applicants. Applicant `i` has programming skill `x[i]` and artistic skill `y[i]`; a hired programmer contributes `x[i]`, a hired artist contributes `y[i]`. Choose disjoint sets of `a` programmers and `b` artists maximizing the total skill sum.

**Input**

- The first line contains `a`, `b`, and `n`.
- Then there are `n` lines, each with two integers `x` and `y`: the applicant's programming and artistic skills.

**Output**

- Print the maximum total skill sum.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 0 ≤ a, b ≤ n
- a + b ≤ n
- 1 ≤ x[i], y[i] ≤ 10^9
