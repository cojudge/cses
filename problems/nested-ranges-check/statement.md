You are given `n` ranges `[x[i], y[i]]`. A range `[a, b]` contains a range `[c, d]` if `a ≤ c` and `d ≤ b`.

For every range, determine whether it contains some other range, and whether it is contained in some other range.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `x[i]` and `y[i]`.

**Output**

Print two lines, each with `n` integers in input order:

- the first line has 1 for each range that contains another range, and 0 otherwise;
- the second line has 1 for each range that is contained in another range, and 0 otherwise.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] < y[i] ≤ 10^9
- No range appears more than once in the input.
