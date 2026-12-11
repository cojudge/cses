You are given `n` ranges `[x[i], y[i]]`. A range `[a, b]` contains a range `[c, d]` if `a ≤ c` and `d ≤ b`.

For every range, count how many other ranges it contains, and how many other ranges contain it.

**Input**

- The first line contains `n`.
- Each of the next `n` lines contains `x[i]` and `y[i]`.

**Output**

Print two lines, each with `n` integers in input order:

- the first line has, for each range, the number of other ranges it contains;
- the second line has, for each range, the number of other ranges that contain it.

**Constraints:**

- 1 ≤ n ≤ 2·10^5
- 1 ≤ x[i] < y[i] ≤ 10^9
- No range appears more than once in the input.
