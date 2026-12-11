An array `x[1], x[2], ..., x[n]` never changes. Answer `q` questions, each asking for the smallest element whose position lies in a given interval `[a, b]`.

**Input**

- The first line contains `n` and `q`.
- The second line contains `n` integers `x[1], ..., x[n]`.
- Then there are `q` lines, each with two integers `a` and `b`.

**Output**

For each question, print the minimum `x[a], ..., x[b]` on its own line.

**Constraints:**

- 1 ≤ n, q ≤ 2·10^5
- 1 ≤ x[i] ≤ 10^9
- 1 ≤ a ≤ b ≤ n
